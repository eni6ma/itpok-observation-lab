#!/usr/bin/env python3
"""Browser UI smoke test against a disposable, patched website checkout.
Requires Python playwright and Chromium; no external network or private recorder.
Uses an explicit synthetic checkpoint fixture to test replay when the 19-row sample has only one checkpoint.
Optionally set PREVIEW_DIR to capture the homepage and replay. Run with --repo /path/to/patched/site.
"""
import argparse, json, os, re, threading
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright

ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);args=ap.parse_args();base=args.repo/'web/public';assets=base/'lab/assets'
# Inline assets for offline testing; this deliberately does not claim production module/worker transport coverage.
math=re.sub(r'\bexport\s+(?=(?:const|function|class)\s)','',(assets/'motion-core.mjs').read_text());motion=re.sub(r'^import .*?;\n','',(assets/'motion.mjs').read_text(),count=1,flags=re.M);motion=re.sub(r'\bexport\s+(?=(?:const|function|class)\s)','',motion)
css=(assets/'theme.css').read_text()+'\n'+(assets/'motion.css').read_text();out=os.getenv('PREVIEW_DIR')
def offline(html):
    html=re.sub(r'<link rel="stylesheet" href="[^\"]*(?:theme|motion)\.css">','',html)
    html=re.sub(r'<script type="module" src="[^\"]*\.js"></script>','',html)
    html=re.sub(r'<script type="module" src="[^\"]*\.mjs"></script>','',html)
    html=html.replace('</head>','<style>'+css+'</style></head>')
    return html.replace('</body>','<script type="module">'+math+'\n'+motion+'</script></body>')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1440,'height':1100});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(offline((base/'index.html').read_text()));page.wait_for_selector('#shannon-motion .itm-card:nth-child(6)');home=page.locator('#shannon-motion');assert home.locator('svg').count()==6
    cards=home.locator('.itm-card');first=cards.nth(0);first.get_by_label('Comparison loss per record').select_option('1');first.get_by_role('button',name='1M',exact=True).click();assert '0%' in first.locator('.itm-metrics').inner_text();assert '100%' in first.locator('.itm-metrics').inner_text();first.get_by_role('button',name='N → ∞').click();assert '∞' in first.locator('.itm-metrics').inner_text()
    first.get_by_role('button',name='Play observation sweep').click();page.wait_for_timeout(450);first.get_by_role('button',name='Pause',exact=True).click()
    entropy=cards.nth(1);entropy.get_by_label('Prior preset').select_option('0');assert '0 bits' in entropy.locator('.itm-metrics').inner_text();entropy.get_by_label('Prior preset').select_option('0.5');assert '1 bits' in entropy.locator('.itm-metrics').inner_text()
    bayes=cards.nth(2);bayes.get_by_label('Likelihood ratio',exact=False).select_option('4');assert '99.902%' in bayes.locator('.itm-metrics').inner_text();bayes.get_by_label('Likelihood ratio',exact=False).select_option('1');assert '50%' in bayes.locator('.itm-metrics').inner_text()
    info=cards.nth(3);info.get_by_label('Channel preset').select_option('1');assert '1 bits' in info.locator('.itm-metrics').inner_text();info.get_by_label('Channel preset').select_option('0.5');assert '0 bits' in info.locator('.itm-metrics').inner_text()
    u=cards.nth(4);assert '∞' in u.locator('.itm-metrics').inner_text();u.get_by_label('Model mode').select_option('positive');assert '2.56' in u.locator('.itm-metrics').inner_text()
    res=cards.nth(5);res.get_by_label('Alphabet size q').select_option('30');assert '0.05477226' in res.locator('.itm-metrics').inner_text()
    page.wait_for_timeout(500)
    if out:
        o=Path(out);o.mkdir(parents=True,exist_ok=True);home.screenshot(path=str(o/'homepage-exhibits.png'))
    page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(150);assert page.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+2')
    if out:home.locator('.itm-card').first.screenshot(path=str(o/'mobile-exhibit.png'))
    page.set_viewport_size({'width':1440,'height':1050});page.set_content(offline((base/'lab/index.html').read_text()));page.wait_for_selector('#public-motion .itm-card');replay=page.locator('#public-motion');assert 'Waiting' in replay.locator('.itm-state').inner_text();
    # Explicit test-only summary fixture. No oracle is invoked and no fixture is shipped as empirical evidence.
    data={'source':'Synthetic UI test fixture (not real observations)','profile':'TEST-ONLY','failed':False,'maxH':10,'chiBand':100,'history':[{'N':10,'H':8,'D0':2,'chi':20,'lag':None,'pair':.2,'band':2.5298},{'N':100,'H':9,'D0':1,'chi':40,'lag':.15,'pair':.12,'band':.8},{'N':1000,'H':9.8,'D0':.2,'chi':42,'lag':.04,'pair':.05,'band':.253}]}
    page.evaluate('(d)=>window.dispatchEvent(new CustomEvent("itpok:public-checkpoints",{detail:d}))',data);assert '1,000' in replay.locator('.itm-metrics').inner_text();assert replay.locator('svg').count()==3
    replay.get_by_role('button',name='← Previous').click();assert '100' in replay.locator('.itm-metrics').inner_text();replay.get_by_role('button',name='← Previous').click();assert '10' in replay.locator('.itm-metrics').inner_text();assert '—' in replay.locator('.itm-metrics').inner_text()
    replay.get_by_role('button',name='Follow latest').click();assert '1,000' in replay.locator('.itm-metrics').inner_text();replay.get_by_label('Playback speed').select_option('250');replay.get_by_role('button',name='Replay checkpoints').click();page.wait_for_timeout(700);assert '1,000' in replay.locator('.itm-metrics').inner_text();assert replay.get_by_role('button',name='Replay checkpoints').is_visible()
    if out:page.wait_for_timeout(500);replay.screenshot(path=str(o/'lab-replay-test-fixture.png'))
    data['failed']=True;page.evaluate('(d)=>window.dispatchEvent(new CustomEvent("itpok:public-checkpoints",{detail:d}))',data);assert 'accepted prefix; input failed' in replay.locator('.itm-state').inner_text()
    page.evaluate('()=>window.dispatchEvent(new CustomEvent("itpok:public-checkpoints",{detail:{source:"Empty",profile:"TEST",history:[]}}))');assert 'Waiting' in replay.locator('.itm-state').inner_text();assert replay.get_by_role('button',name='Replay checkpoints').is_disabled()
    assert not errors,errors
    print('PASS: six equation-driven animated exhibits; input changes; play/pause; responsive layout; public replay stepping, speed, missing values, failure and clear; no JS errors.')
    browser.close()
