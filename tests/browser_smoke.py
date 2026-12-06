#!/usr/bin/env python3
"""Offline Chromium UI integration test using the real worker handler with in-memory transport and asset fixtures.
Install playwright and chromium. No real recorder is fabricated; missing WASM is tested.
For deployment, additionally serve web/public over HTTP and repeat the checks with actual WASM.
"""
import json
import re
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]/'web/public/lab'
core=re.sub(r'\bexport\s+(?=(?:const|function|class)\s)', '', (ROOT/'core.mjs').read_text())
worker=re.sub(r'^import .*?;\n','',(ROOT/'worker.mjs').read_text(),count=1,flags=re.M)
# Use the real worker handler and analysis engine; transport is a test-only in-memory shim.
worker=core+'\nconst sample='+json.dumps((ROOT/'data/supplied-excerpt.ndjson').read_text())+';\nconst fetch=async u=>String(u).endsWith(".ndjson")?new Response(sample):new Response("Not found",{status:404});\n'+worker
app=re.sub(r'^import .*?;\n','',(ROOT/'app.js').read_text(),count=1,flags=re.M)
app=app.replace("new Worker(new URL('./worker.mjs',import.meta.url),{type:'module'})", "new OfflineWorker()")
shim="class OfflineWorker { constructor(){const owner=this; this.handler=(()=>{let onmessage;const postMessage=data=>setTimeout(()=>owner.onmessage?.({data}),0);"+worker+"\nreturn onmessage;})();}postMessage(data){setTimeout(()=>this.handler({data}),0);}}\n"
html=(ROOT/'index.html').read_text().replace('<link rel="stylesheet" href="./assets/theme.css">','<style>'+(ROOT/'assets/theme.css').read_text()+'</style>').replace('<script type="module" src="./app.js"></script>','')
html=html.replace('</body>','<script type="module">'+core+'\n'+shim+app.replace('</script','<\\/script')+'</script></body>')
with sync_playwright() as p:
    chromium=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium')
    browser=p.chromium.launch(executable_path=chromium if Path(chromium).exists() else None,headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1050}); errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.set_content(html);page.wait_for_function("document.querySelector('#status').textContent.includes('Archive loaded')",timeout=20000)
    assert '1,216' in page.locator('#observed-cards').inner_text()
    assert page.locator('#transcript>div').count()==19
    if os.getenv('PREVIEW_DIR'):
        out=Path(os.environ['PREVIEW_DIR']);out.mkdir(exist_ok=True,parents=True)
        page.screenshot(path=str(out/'desktop.png'));page.add_style_tag(content='.top{position:static!important}');page.locator('#frequency').screenshot(path=str(out/'frequency.png'));page.add_style_tag(content='.top{position:sticky!important}')
    page.get_by_role('button',name='5B',exact=True).click(); assert page.locator('#n-display').inner_text()=='5,000,000,000'; assert page.locator('#retain').inner_text()=='100%'
    page.locator('#limit').click();assert '∞' in page.locator('#n-display').inner_text()
    page.locator('#n-custom').fill('10000000000000000000000000000');assert page.locator('#n-display').inner_text().replace(',','')=='10000000000000000000000000000'
    page.locator('#use-actual').click();assert page.locator('#n-display').inner_text()=='19'
    page.locator('#freq-position').select_option('3');page.locator('#freq-units').select_option('resid');assert page.locator('#histogram svg rect').count()==70
    page.locator('#detail-btn').click();page.wait_for_function("document.querySelector('#detail-metrics').textContent.includes('Paired observations')");assert page.locator('#joint svg rect').count()>0
    page.locator('#matrix-btn').click();page.wait_for_function("document.querySelector('#matrix-note').textContent.includes('first 19')");assert page.locator('#matrix button').count()==4096
    page.locator('#experiment').select_option('joint-leak');page.locator('#strength').fill('100');page.locator('#s-count').fill('2000');page.locator('#run-synth').click();page.wait_for_function("document.querySelector('#synth-metrics').textContent.includes('Synthetic accepted')");assert '1,216' in page.locator('#observed-cards').inner_text()
    page.locator('#probe').click();page.wait_for_function("!document.querySelector('#error').hidden");assert '404' in page.locator('#error').inner_text();page.wait_for_function("!document.querySelector('#latest').disabled");page.locator('#latest').click();page.wait_for_function("document.querySelector('#preview-count').textContent.includes('19 matching')")
    page.set_viewport_size({'width':390,'height':844});page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(300)
    widths=page.evaluate('({scroll:document.documentElement.scrollWidth,client:document.documentElement.clientWidth})');print('mobile document width:',widths)
    assert widths['scroll']<=widths['client']+2
    if os.getenv('PREVIEW_DIR'):page.screenshot(path=str(out/'mobile.png'))
    print('PASS: worker handler with test transport, archive, theory controls, histogram, relationship, matrix, synthetic isolation, missing WASM, responsive layout. JS errors:',errors)
    assert not errors
    browser.close()
