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
from entropy_browser_bundle import inline,entropy_bundle

ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);args=ap.parse_args();base=args.repo/'web/public';assets=base/'lab/assets'
# Inline assets for offline testing; this deliberately does not claim production module/worker transport coverage.
math=inline(assets/'motion-core.mjs');motion=inline(assets/'motion.mjs')
css='\n'.join((assets/n).read_text() for n in ['theme.css','motion.css','entropy.css','suite.css']);out=os.getenv('PREVIEW_DIR')
def offline(html):
    html=re.sub(r'<link rel="stylesheet" href="[^\"]*(?:theme|motion|entropy|suite)\.css">','',html)
    html=re.sub(r'<script type="module" src="[^\"]*\.js"></script>','',html)
    html=re.sub(r'<script type="module" src="[^\"]*\.mjs"></script>','',html)
    html=html.replace('</head>','<style>'+css+'</style></head>')
    return html.replace('</body>','<script type="module">'+entropy_bundle(assets)+math+'\n'+motion+'</script></body>')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1440,'height':1100});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(offline((base/'index.html').read_text()));page.wait_for_selector('#shannon-motion .itm-card:nth-child(6)');home=page.locator('#shannon-motion');assert home.locator('svg').count()==6
    cards=home.locator('.itm-card');first=cards.nth(0);first.get_by_label('Comparison loss per record').select_option('1');first.get_by_role('button',name='1M',exact=True).click();assert '0%' in first.locator('.itm-metrics').inner_text();assert '100%' in first.locator('.itm-metrics').inner_text();first.get_by_role('button',name='N → ∞').click();assert '∞' in first.locator('.itm-metrics').inner_text()
    first.get_by_role('button',name='Play observation sweep').click();page.wait_for_timeout(450);first.get_by_role('button',name='Pause',exact=True).click()
    entropy=cards.nth(1);entropy.get_by_label('Prior preset').select_option('0');assert '0 bits' in entropy.locator('.itm-metrics').inner_text();entropy.get_by_label('Prior preset').select_option('0.5');assert '1 bits' in entropy.locator('.itm-metrics').inner_text()
    bayes=cards.nth(2);bayes.get_by_label('Likelihood ratio',exact=False).select_option('4');assert '99.902%' in bayes.locator('.itm-metrics').inner_text();bayes.get_by_label('Likelihood ratio',exact=False).select_option('1');assert '50%' in bayes.locator('.itm-metrics').inner_text()
    info=cards.nth(3);info.get_by_label('Channel preset').select_option('1');assert '1 bits' in info.locator('.itm-metrics').inner_text();info.get_by_label('Channel preset').select_option('0.5');assert '0 bits' in info.locator('.itm-metrics').inner_text()
    u=cards.nth(4);assert '∞' in u.locator('.itm-metrics').inner_text();u.get_by_label('Model mode').select_option('positive');assert '999,109,276.7111' in u.locator('.itm-metrics').inner_text()
    res=cards.nth(5);res.get_by_label('Alphabet size q').select_option('30');assert '0.05477226' in res.locator('.itm-metrics').inner_text()
    # Homepage presets, exact custom controls and large-space probability.
    assert first.locator('#home-equiv-preset').input_value()=='credential-canonical'
    assert '999.1093 bits' in first.locator('.itm-metrics').inner_text()
    first.locator('#home-equiv-preset').select_option('static-plus-masks')
    assert '2,152.8865 bits' in first.locator('.itm-metrics').inner_text()
    assert '10^-649' in first.locator('.itm-metrics').inner_text()
    first.locator('#home-equiv-exact').fill('1253.2335');assert '1,253.2335 bits' in first.locator('.itm-metrics').inner_text()
    first.locator('#home-equiv-exact').fill('0');assert first.locator('#home-equiv-exact').get_attribute('aria-invalid')=='true';assert '1,253.2335 bits' in first.locator('.itm-metrics').inner_text()
    first.locator('#home-equiv-preset').select_option('credential-canonical')
    u.locator('#home-unicity-preset').select_option('static-plus-masks');u.locator('#home-unicity-loss-select').select_option('full');assert '1.0000 records' in u.locator('.itm-metrics').inner_text()
    u.locator('#home-unicity-loss-select').select_option('custom');u.locator('#home-unicity-loss-exact').fill('2000');assert 'Choose valid' not in u.locator('.itm-metrics').inner_text()
    u.locator('#home-unicity-preset').select_option('credential-canonical');assert 'Choose valid' in u.locator('.itm-metrics').inner_text()
    u.get_by_label('Model mode').select_option('zero');assert '∞' in u.locator('.itm-metrics').inner_text()
    inventory=page.locator('#entropy-inventory');assert inventory.locator('.ent-bar').count()==10;assert inventory.evaluate("el=>{const w=[...el.querySelectorAll('.ent-track')].map(x=>x.getBoundingClientRect().width);return Math.max(...w)-Math.min(...w)<1}")
    inventory.get_by_label('Chart scale').select_option('probability');assert '10^-649' in inventory.inner_text();inventory.locator('.ent-bar').last.click();assert 'Static plus ideal event masks' in inventory.locator('.ent-detail h3').inner_text()
    inventory.get_by_label('Chart scale').select_option('retained');inventory.get_by_role('button',name='N → ∞').click();assert '2,152.8865 bits' in inventory.inner_text()
    assert page.locator('#opening-argument > p').count()==8
    page.wait_for_timeout(500)
    if out:

        o=Path(out);o.mkdir(parents=True,exist_ok=True);page.add_style_tag(content='.top{position:static!important}');page.locator('.ent-hero-metrics').screenshot(path=str(o/'homepage-entropy-cards.png'));home.screenshot(path=str(o/'homepage-exhibits.png'));inventory.get_by_label('Chart scale').select_option('bits');page.wait_for_timeout(500);inventory.screenshot(path=str(o/'entropy-inventory.png'))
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
