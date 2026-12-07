import {MotionPlot} from './motion.mjs';
const by=(r,s)=>r.querySelector(s), emit=(name,detail)=>window.dispatchEvent(new CustomEvent('itpok:'+name,{detail}));
const num=(v,d=7)=>Number.isFinite(v)?v.toLocaleString('en-US',{maximumFractionDigits:d}):'--';
const STEP_ORDER=[
 {id:'unlimited',step:'1',label:'Unicity Distance (Actual N)'},
 {id:'observe',step:'2',label:'Public Records & Transcript'},
 {id:'public-motion',step:'3',label:'Animated Replay'},
 {id:'frequency',step:'4',label:'Frequency & Chi-Square'},
 {id:'correlation',step:'5',label:'Correlation & Pairs'},
 {id:'falsification',step:'6',label:'Falsification Controls'},
 {id:'academy',step:'7',label:'Shannon Theory'},
 {id:'reproduce',step:'8',label:'Export & Reproduce'}
];

export function mountSuite(root){
 if(root.dataset.mounted)return;root.dataset.mounted='1';root.classList.add('itm','its');
 root.innerHTML=`
 <div class="itm-eyebrow">Live automated test console · public observation only</div>
 <div class="its-head">
   <div>
     <h2>Run the entire test</h2>
     <p class="itm-small">Press any single test button on the left to reset local demo state, run live zero-import WebAssembly proofs, and inspect the BLOCKED verdict and Unicity Distance on the right.</p>
   </div>
   <div class="its-top-toolbar" role="toolbar" aria-label="Quick reset and data controls">
     <button type="button" class="its-btn-reset" id="its-hard-reset">↺ Full Reset &amp; Blow Out Data</button>
     <a class="button" href="#observe">Manage data ↗</a>
   </div>
 </div>
 <p class="itm-small its-reset-status" id="its-reset-status" role="status" aria-live="polite"></p>

 <div class="its-layout its-main-grid">
   <div class="itm-card its-controls" id="its-controls-card">
     <div class="itm-eyebrow">One-click automated tests (auto-resets &amp; runs)</div>
     <div class="its-btn-stack" role="group" aria-label="Single-button automated proof tests">
       <button type="button" class="primary its-btn-big" id="its-run-10k" data-auto-target="10000" disabled>
         <span>⚡ Run 10K Proof Test</span>
         <small>Reset + generate 10,000 WASM proofs + 231 checks (~0.4s)</small>
       </button>
       <button type="button" class="its-btn-big" id="its-run-100k" data-auto-target="100000" disabled>
         <span>▶ Run 100K Full Benchmark</span>
         <small>Reset + generate 100,000 WASM proofs + 231 checks (~3.1s)</small>
       </button>
       <button type="button" class="its-btn-big" id="its-run-200k" data-auto-target="200000" disabled>
         <span>▶ Run 200K Max Stress Test</span>
         <small>Reset + generate 200,000 WASM proofs + 231 checks (~6.2s)</small>
       </button>
       <button type="button" class="its-btn-big its-btn-secondary" id="its-run-loaded" disabled>
         <span>▶ Analyze Currently Loaded / Imported Archive</span>
         <small>Run all 231 checks on the active transcript without regenerating</small>
       </button>
     </div>

     <div class="its-ctrl-row">
       <button type="button" class="its-btn-reset" id="its-form-reset">↺ Full Reset &amp; Wipe</button>
       <button type="button" id="its-stop" disabled>■ Stop current run</button>
     </div>

     <p class="itm-small" id="its-available">Waiting for the public worker…</p>

     <details class="its-advanced" id="its-advanced">
       <summary>Advanced profile &amp; custom mode options</summary>
       <div class="its-advanced-body">
         <label for="its-source">Input mode</label>
         <select id="its-source">
           <option value="generate" selected>Generate fresh WASM proofs, then analyze</option>
           <option value="loaded">Analyze currently loaded / imported records</option>
         </select>
         <label for="its-profile">Recorder profile</label>
         <select id="its-profile">
           <option value="horner" selected>Current · 64 × 70 (50,050 UTF-8)</option>
           <option value="legacy">Legacy · 64 × 70 (int τ)</option>
         </select>
         <label for="its-target">Recorder target</label>
         <select id="its-target">
           <option value="10000" selected>10,000 proofs</option>
           <option value="100000">100,000 proofs</option>
           <option value="200000">200,000 proofs</option>
         </select>
         <button type="button" class="primary" id="its-run" disabled>▶ Run custom configuration</button>
       </div>
     </details>
   </div>

   <div class="itm-card its-verdict-hero" id="its-verdict" data-state="idle">
     <div class="its-verdict-top">
       <span class="itm-eyebrow" id="its-verdict-eyebrow">Registered statistical challenge · 64 × 70</span>
       <span class="its-verdict-badge" id="its-verdict-badge">STANDBY</span>
       <span class="its-light" aria-hidden="true"></span>
     </div>
     <div class="its-verdict-main">
       <strong id="its-verdict-word">READY</strong>
       <p id="its-verdict-detail" role="status">Press "⚡ Run 10K Proof Test" on the left to reset, mint 10,000 live WASM proofs, run all 231 registered checks, and display the BLOCKED verdict here.</p>
     </div>
     <div class="its-evidence-pills" id="its-evidence-pills" aria-label="Actual run evidence metrics">
       <div class="its-pill"><span>Actual proofs (N)</span><strong id="its-ev-n">0</strong></div>
       <div class="its-pill"><span>Max χ² / band (≤ 160)</span><strong id="its-ev-chi">--</strong></div>
       <div class="its-pill"><span>Max |r| / band (8/√N)</span><strong id="its-ev-r">--</strong></div>
       <div class="its-pill"><span>Shannon Unicity (D = 0)</span><strong id="its-ev-unicity">∞ · 999.1093 bits</strong></div>
     </div>
     <div class="its-evidence-jump" id="its-evidence-jump" hidden>
       <span class="its-jump-label">Step through this run's actual evidence:</span>
       <button type="button" class="primary" id="its-go-unicity">1. View Unicity Distance at Actual N →</button>
       <a class="button" href="#observe">2. Transcript</a>
       <a class="button" href="#frequency">3. Frequency</a>
       <a class="button" href="#correlation">4. Correlation</a>
       <a class="button" href="#falsification">5. Falsification</a>
       <button type="button" id="its-dl-report">Download JSON</button>
     </div>
     <div class="its-scope">Scope: public statistical uniformity and correlation suite (231 registered checks). Attack / root recovery: not evaluated by the public statistical suite.</div>
   </div>
 </div>

 <div class="itm-card its-progress">
   <div class="its-head">
     <div>
       <div class="itm-eyebrow">Execution activity</div>
       <h3 id="its-phase">Waiting for a test</h3>
     </div>
     <span id="its-live" class="its-live">IDLE</span>
   </div>
   <div class="itm-metrics">
     <div class="itm-metric"><span>Public records scanned / target</span><strong id="its-rows">0 / --</strong></div>
     <div class="itm-metric"><span>Checks completed / total</span><strong id="its-check-count">0 / --</strong></div>
     <div class="itm-metric"><span>Current operation</span><strong class="its-operation" id="its-operation">--</strong></div>
   </div>
   <label class="itm-label" for="its-progress-rows">Public records</label>
   <progress id="its-progress-rows" value="0" max="1"></progress>
   <label class="itm-label" for="its-progress-checks">Public checks</label>
   <progress id="its-progress-checks" value="0" max="1"></progress>
   <p class="itm-small" id="its-progress-detail" role="status" aria-live="polite">Actual worker messages advance these counters.</p>
   <div class="its-chart-wrap">
     <h3>Completed checks during this run</h3>
     <div class="itm-chart" id="its-run-chart"></div>
   </div>
   <details class="its-checklist" open>
     <summary>Check-by-check results</summary>
     <div id="its-checks"><p class="itm-small">Results appear here after the independent suite finishes.</p></div>
   </details>
 </div>`;

 const $=s=>by(root,s);
 const source=$('#its-source'),target=$('#its-target'),profile=$('#its-profile'),run=$('#its-run'),stop=$('#its-stop'),runLoaded=$('#its-run-loaded'),hardReset=$('#its-hard-reset'),formReset=$('#its-form-reset'),goUnicity=$('#its-go-unicity'),dlReport=$('#its-dl-report'),plot=new MotionPlot($('#its-run-chart'));
 const autoButtons=[...root.querySelectorAll('[data-auto-target]')];
 let availability={busy:true,N:0,failed:false},job=false,points=[],result=null,lastEvidence=null,chartFrame=0;
 const set=(id,value)=>{const el=$(id);if(el)el.textContent=String(value)};
 const verdict=(state,word,detail,badge)=>{
  $('#its-verdict').dataset.state=state;
  set('#its-verdict-word',word);
  set('#its-verdict-detail',detail);
  set('#its-verdict-badge',badge||(state==='blocked'?'BLOCKED · ALL 231 CHECKS PASSED':state==='running'?'TESTING LIVE':state==='departure'?'BAND EXCEEDED':state==='error'?'RECOVERY AVAILABLE':state==='inconclusive'?'BELOW 10K GATE':'STANDBY'));
 };

 function updateEvidencePills(r){
  if(!r){
   set('#its-ev-n',num(availability.N||0,0));
   set('#its-ev-chi','--');
   set('#its-ev-r','--');
   set('#its-ev-unicity','∞ · 999.1093 bits');
   $('#its-evidence-jump').hidden=true;
   return;
  }
  const s=r.summary||{};
  set('#its-ev-n',`${num(r.N,0)} (${r.completed}/${r.total})`);
  set('#its-ev-chi',`${num(s.maxChi,2)} / ≤ ${num(s.chiBand,0)}`);
  const maxR=Math.max(s.lag??0,s.pair??0);
  set('#its-ev-r',`${Number.isFinite(maxR)?num(maxR,5):'--'} / ≤ ${num(s.band,5)}`);
  set('#its-ev-unicity',`∞ at N = ${num(r.N,0)} (999.1093 bits)`);
  $('#its-evidence-jump').hidden=false;
 }

 function controls(){
  const locked=job||availability.busy;
  for(const b of autoButtons)b.disabled=locked;
  runLoaded.disabled=locked||!availability.N||availability.failed;
  target.disabled=profile.disabled=locked||source.value!=='generate';
  source.disabled=locked;
  run.disabled=locked||(source.value==='loaded'&&(!availability.N||availability.failed));
  hardReset.disabled=formReset.disabled=false;
  stop.disabled=!job||!availability.canStop;
  set('#its-available',`${num(availability.N||0,0)} accepted records · ${availability.source||'No source'}${availability.failed?' · source stopped (click Full Reset to recover)':''}`);
  if(!result)set('#its-ev-n',num(availability.N||0,0));
 }

 function progress(d){
  const n=Math.max(0,d.scanned||0),N=Math.max(0,d.records||0),c=Math.max(0,d.completed||0),t=Math.max(0,d.total||0);
  set('#its-phase',d.stage||'Running');
  set('#its-operation',d.operation||d.stage||'Running');
  set('#its-rows',`${num(n,0)} / ${N?num(N,0):'--'}`);
  set('#its-check-count',`${num(c,0)} / ${t?num(t,0):'--'}`);
  set('#its-progress-detail',d.detail||'');
  for(const [id,v,max] of [['#its-progress-rows',n,N],['#its-progress-checks',c,t]]){
   const p=$(id);p.max=Math.max(1,max);p.value=Math.min(v,p.max);
  }
  if(t){
   if(!points.length)points.push([0,0]);
   if(points.at(-1)[1]!==c)points.push([points.length,c]);
   cancelAnimationFrame(chartFrame);
   chartFrame=requestAnimationFrame(()=>draw(t));
  }
 }

 function draw(total=1){
  const xmax=Math.max(1,points.length-1);
  plot.render({xmin:0,xmax,ymin:0,ymax:Math.max(1,total),xticks:[0,xmax],xFormat:v=>String(Math.round(v)),ylabel:'Completed checks',xlabel:'Reported check updates (not elapsed time)',description:'Actual completed public checks; no artificial progress',series:[{label:'Completed operations',points:points.length?points:[[0,0]],dots:true},{label:'Planned checks',points:[[0,total],[xmax,total]],dash:true}],marker:points.length?points.at(-1)[0]:0});
 }

 function prepareRun(detailText){
  cancelAnimationFrame(chartFrame);
  points=[];result=null;
  updateEvidencePills(null);
  $('#its-checks').replaceChildren();
  progress({stage:'Preparing test',detail:detailText||'Waiting for the first worker report'});
  draw();
  verdict('running','RUNNING',detailText||'The worker is executing the selected public test.');
  set('#its-live','RUNNING');
  set('#its-reset-status','');
  root.classList.add('its-running');
 }

 function downloadCurrentReport(){
  if(!result)return;
  const url=URL.createObjectURL(new Blob([JSON.stringify(result,null,2)+'\n'],{type:'application/json'}));
  const a=document.createElement('a');a.href=url;a.download='public-suite-'+result.N+'.json';a.click();
  setTimeout(()=>URL.revokeObjectURL(url),2000);
 }

 function showResult(r){
  result=r;job=false;root.classList.remove('its-running');
  set('#its-live','COMPLETE');
  progress({stage:'Complete',operation:'Public suite finished',detail:r.scope,scanned:r.scanned,records:r.records,completed:r.completed,total:r.total});
  const v=r.status;
  if(v==='blocked')verdict('blocked','BLOCKED','Registered statistical challenge: all declared public bands passed across '+num(r.N,0)+' proofs. Actual output is synced to the Unicity Distance calculator below. This is not a verified attack rejection or proof of secrecy.','BLOCKED · ALL 231 CHECKS PASSED');
  else if(v==='departure')verdict('departure','OUT OF BAND','A registered statistical check departed from its band. Root recovery / successful hacking has not been demonstrated.');
  else if(v==='error')verdict('error','ERROR','Public interpreter or independent analysis integrity check failed. Click Full Reset & Blow Out Data to recover.');
  else verdict('inconclusive','INCONCLUSIVE','No registered decision at N = '+num(r.N,0)+': press "⚡ Run 10K Proof Test" on the left to execute a registered 10,000-proof checkpoint.');
  updateEvidencePills(r);
  const box=$('#its-checks');box.replaceChildren();
  const table=document.createElement('table');
  const h=table.createTHead().insertRow();
  for(const x of ['Check','Result','Details']){const th=document.createElement('th');th.textContent=x;h.append(th)}
  const body=table.createTBody();
  for(const x of r.checks){
   const row=body.insertRow();
   row.insertCell().textContent=x.name;
   const cell=row.insertCell();cell.textContent=x.status;cell.className='its-check-'+x.status;
   row.insertCell().textContent=x.detail;
  }
  box.append(table);
  const b=document.createElement('button');b.type='button';b.textContent='Download full test report';b.addEventListener('click',downloadCurrentReport);
  box.append(b);
  controls();
 }

 function launchAutoTarget(count){
  job=true;
  source.value='generate';
  profile.value='horner';
  target.value=String(count);
  prepareRun('Resetting local demo ledger and minting '+num(count,0)+' live WASM proofs...');
  controls();
  emit('suite-request',{mode:'generate',target:count,profile:'horner',autoReset:true});
 }

 for(const b of autoButtons){
  b.addEventListener('click',()=>launchAutoTarget(Number(b.dataset.autoTarget)||10000));
 }

 runLoaded.addEventListener('click',()=>{
  job=true;
  source.value='loaded';
  prepareRun('Running all 231 checks on the currently loaded transcript...');
  controls();
  emit('suite-request',{mode:'loaded',target:Number(target.value),profile:profile.value,autoReset:false});
 });

 run.addEventListener('click',()=>{
  job=true;
  const isGen=source.value==='generate';
  prepareRun(isGen?'Resetting local demo ledger and minting '+num(Number(target.value)||10000,0)+' live WASM proofs...':'Executing public suite on currently loaded records.');
  controls();
  emit('suite-request',{mode:source.value,target:Number(target.value),profile:profile.value,autoReset:isGen});
 });

 function triggerHardReset(){
  job=false;
  cancelAnimationFrame(chartFrame);
  points=[];result=null;lastEvidence=null;
  root.classList.remove('its-running');
  $('#its-checks').replaceChildren();
  const msg=document.createElement('p');msg.className='itm-small';msg.textContent='Workspace wiped cleanly. Press "⚡ Run 10K Proof Test" to run a fresh automated test.';
  $('#its-checks').append(msg);
  progress({stage:'Resetting workspace',operation:'Blowing out records & reservations',detail:'Clearing loaded data, charts, and local demo nonce reservations',scanned:0,records:0,completed:0,total:0});
  draw();
  verdict('idle','READY','Full reset complete: all prior records, charts, and local demo nonce reservations were cleared. Press any test button on the left to run again.','CLEAN · READY');
  set('#its-live','IDLE');
  set('#its-reset-status','Full reset complete: data and local demo nonce reservations cleared.');
  updateEvidencePills(null);
  emit('suite-hard-reset',{profile:'horner'});
  controls();
 }
 hardReset.addEventListener('click',triggerHardReset);
 formReset.addEventListener('click',triggerHardReset);

 goUnicity.addEventListener('click',()=>{
  emit('apply-actual-n',{N:result?.N||availability.N||0});
  emit('navigate-section',{id:'unlimited',scroll:true});
 });

 dlReport.addEventListener('click',downloadCurrentReport);
 stop.addEventListener('click',()=>emit('suite-stop',{}));
 source.addEventListener('change',controls);

 window.addEventListener('itpok:suite-availability',e=>{availability=e.detail;controls()});
 window.addEventListener('itpok:suite-progress',e=>{if(job)progress(e.detail)});
 window.addEventListener('itpok:suite-result',e=>{if(job)showResult(e.detail)});
 window.addEventListener('itpok:suite-error',e=>{
  job=false;root.classList.remove('its-running');
  set('#its-live','STOPPED');set('#its-phase','Stopped');
  set('#its-progress-detail',e.detail.message);
  verdict('error','STOPPED',e.detail.message+' Press "↺ Full Reset & Blow Out Data" to clear reservations and recover.');
  controls();
 });
 window.addEventListener('itpok:suite-reset-complete',()=>{
  set('#its-phase','Clean workspace ready');
  set('#its-operation','Idle (reset verified)');
  set('#its-progress-detail','All records, charts, and local demo nonce reservations cleared. Ready to run.');
  controls();
 });
 window.addEventListener('itpok:public-checkpoints',e=>{
  const d=e.detail,identity=d.revision??JSON.stringify([d.source,d.profile,d.failed,d.history.at(-1)?.N??0]);
  if(!job&&result&&identity!==lastEvidence){
   result=null;
   updateEvidencePills(null);
   verdict('idle','READY','The observation population changed. Press a test button on the left to run again.');
   $('#its-checks').replaceChildren();
   set('#its-live','IDLE');set('#its-phase','Results are stale');
  }
  lastEvidence=identity;
 });
 if(window.__itpokSuiteAvailability){availability=window.__itpokSuiteAvailability;controls()}
 draw();controls();
}

export function mountViews(){
 const nav=document.querySelector('.navstrip');
 if(!nav||nav.dataset.itsViews)return;
 nav.dataset.itsViews='1';
 const anchors=[...nav.querySelectorAll('a[href^="#"]')].filter(a=>document.getElementById(a.hash.slice(1)));
 if(!anchors.length)return;
 const sections=anchors.map(a=>document.getElementById(a.hash.slice(1)));

 const bar=document.createElement('div');
 bar.className='its-viewbar';
 bar.innerHTML='<div><strong>Evidence Navigator</strong><small>Step through your live run evidence or view everything on one page without losing data.</small></div><div class="its-toggle" role="group" aria-label="Laboratory layout"><button type="button" data-view="tabs" aria-pressed="true">Tabs</button><button type="button" data-view="all" aria-pressed="false">Unified page</button></div>';
 nav.before(bar);

 sections.forEach((sec,idx)=>{
  if(sec.querySelector('.its-stepper'))return;
  const prev=sections[idx-1],next=sections[idx+1];
  const prevMeta=prev?STEP_ORDER.find(x=>x.id===prev.id):null;
  const nextMeta=next?STEP_ORDER.find(x=>x.id===next.id):null;
  const stepper=document.createElement('div');
  stepper.className='its-stepper';
  stepper.innerHTML=`<span class="its-step-index">Evidence Step ${idx+1} of ${sections.length}</span><div class="its-step-btns">${prev?`<a class="button" href="#${prev.id}">← ${prevMeta?prevMeta.label:prev.id}</a>`:''}<a class="button" href="#test-console">↑ Test &amp; Reset</a>${next?`<a class="button primary" href="#${next.id}">Next: ${nextMeta?nextMeta.label:next.id} →</a>`:''}</div>`;
  sec.append(stepper);
 });

 let mode='tabs',selected=sections.find(s=>'#'+s.id===location.hash)||sections[0];
 try{if(sessionStorage.getItem('itpok-view')==='all')mode='all'}catch{}

 function render(){
  for(const s of sections)s.hidden=mode==='tabs'&&s!==selected;
  for(const a of anchors){
   if(a.hash==='#'+selected.id&&mode==='tabs'){
    a.setAttribute('aria-current','location');
    a.scrollIntoView?.({block:'nearest',inline:'nearest'});
   }else{
    a.removeAttribute('aria-current');
   }
  }
  nav.classList.toggle('its-tabs',mode==='tabs');
  for(const b of bar.querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.view===mode));
  try{sessionStorage.setItem('itpok-view',mode)}catch{}
 }

 function select(s,scroll=false){
  if(!s)return;
  selected=s;
  render();
  if(scroll)requestAnimationFrame(()=>s.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}));
 }

 for(const b of bar.querySelectorAll('button'))b.onclick=()=>{mode=b.dataset.view;render()};
 for(const a of anchors)a.addEventListener('click',e=>{if(mode==='tabs'){e.preventDefault();history.replaceState(null,'',a.hash);select(document.getElementById(a.hash.slice(1)),true)}});
 document.addEventListener('click',e=>{
  const a=e.target.closest('a[href^="#"]');
  if(!a||nav.contains(a)||mode!=='tabs')return;
  const s=sections.find(x=>'#'+x.id===a.hash);
  if(s){e.preventDefault();history.replaceState(null,'',a.hash);select(s,true)}
 });
 window.addEventListener('itpok:navigate-section',({detail})=>{
  const s=document.getElementById(detail?.id);
  if(s){history.replaceState(null,'','#'+s.id);select(s,detail?.scroll!==false)}
 });
 window.addEventListener('hashchange',()=>select(sections.find(s=>'#'+s.id===location.hash),true));
 render();
}

export function mountLabMotion(){
 const root=document.querySelector('[data-itpok-suite]');
 if(root){mountSuite(root);mountViews()}
}
if(typeof document!=='undefined'){
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mountLabMotion,{once:true});
 else mountLabMotion();
}
