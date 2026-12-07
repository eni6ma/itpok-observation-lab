// Public observer suite; no oracle, private memory, root, or attack harness access.
// All work counters count actual completed operations, never timers or invented results.
export async function runPublicSuite({raw,profile,Analyzer,baseline,source,failed=false,onProgress=()=>{},yieldWork=()=>Promise.resolve(),chunk=1000}){
  if(!Array.isArray(raw)||!raw.length)throw Error('Load or generate public records before running the full test.');
  if(failed)throw Error('The source stopped with an error; an accepted prefix is not a completed test.');
  if(!profile||!baseline||baseline.N!==raw.length)throw Error('Source summary does not match the accepted population.');
  const width=profile.q.length, pairs=profile.pairs.length,N=raw.length;
  const total=5+3*width+pairs+2; // schema, nonce, count, validation, parity; chi, entropy, lag; pair; holdout, gate
  const checks=[];let scanned=0;
  const emit=(stage,detail='')=>onProgress({stage,detail,scanned,records:N,completed:checks.length,total});
  const check=(name,status,detail)=>{checks.push({name,status,detail});emit(name,detail)};
  const replay=new Analyzer(profile);
  emit('Independent transcript scan','Reparse and recompute the public statistics from accepted NDJSON.');
  for(let i=0;i<N;i++){replay.add(raw[i]);scanned=i+1;if(scanned%chunk===0||scanned===N){emit('Independent transcript scan',`${scanned.toLocaleString('en-US')} / ${N.toLocaleString('en-US')} rows revalidated`);await yieldWork();}}
  const s=replay.snapshot();
  check('Exact public schema','pass',`${N} rows accepted by the interpreter`);
  check('Nonce uniqueness and τ binding',s.unique===N?'pass':'fail',`${s.unique} distinct identifiers; parser checked hexadecimal correspondence`);
  check('Accepted record count',s.N===N?'pass':'fail',`${s.N} / ${N}`);
  check('Reported validation fields',s.validationOnes===N?'pass':'fail',`${s.validationOnes} positive reported bits; nonce binding checked by parser`);
  const same=JSON.stringify(s)===JSON.stringify(baseline);
  check('Independent accumulator parity',same?'pass':'fail',same?'Recomputed snapshot equals the original worker snapshot':'Recomputed snapshot differs');
  for(let j=0;j<width;j++){
    const v=s.chis[j],adequate=N/profile.q[j]>=5;
    check(`Frequency χ² · position ${j}`,v==null||!adequate?'undefined':v<=s.chiBand?'pass':'fail',`χ² = ${v??'undefined'}; reference ≤ ${s.chiBand}; E/bin = ${N/profile.q[j]}`);
    if(j%8===7)await yieldWork();
  }
  for(let j=0;j<width;j++){
    const v=s.hs[j],max=Math.log2(profile.q[j]);
    check(`Marginal entropy · position ${j}`,Number.isFinite(v)&&v>=-1e-10&&v<=max+1e-10?'diagnostic':'fail',`${v} bits / ${max} maximum; not root entropy`);
    if(j%8===7)await yieldWork();
  }
  for(let j=0;j<width;j++){
    const v=s.lags[j];check(`Lag-one Pearson · position ${j}`,v==null?'undefined':Math.abs(v)<=s.band?'pass':'fail',`r = ${v??'undefined'}; band ±${s.band}`);
    if(j%8===7)await yieldWork();
  }
  for(const [j,p] of s.pairs.entries()){
    check(`Registered Pearson · ${p.a} ↔ ${p.b}`,p.r==null?'undefined':Math.abs(p.r)<=s.band?'pass':'fail',`r = ${p.r??'undefined'}; band ±${s.band}`);
    if(j%8===7)await yieldWork();
  }
  check('Public holdout predictor',s.holdout.test?'diagnostic':'undefined',`${s.holdout.test} holdout rows; diagnostic only, not a private-root comparison`);
  const observedDeparture=s.adequate&&(s.maxChi>s.chiBand||(s.lagMax!==null&&s.lagMax>s.band)||(s.pairMax!==null&&s.pairMax>s.band));
  const gate=!s.gate?'undefined':observedDeparture?'fail':!s.defined||!s.adequate?'undefined':s.inside?'pass':'fail';
  check('Registered checkpoint decision',gate,!s.gate?'Descriptive count; registered checkpoints are 10K, 100K, 200K':observedDeparture?'One or more registered public bands exceeded':!s.defined||!s.adequate?'Insufficient observations or undefined correlations':s.inside?'All registered public bands satisfied':'One or more registered public bands exceeded');
  const integrity=checks.slice(0,5).every(c=>c.status==='pass')&&checks.filter(c=>c.name.startsWith('Marginal entropy')).every(c=>c.status!=='fail');
  const status=!integrity?'error':gate==='pass'?'blocked':gate==='fail'?'departure':'inconclusive';
  return {source,profile:s.profile,N,status,registered:s.gate,checks,completed:checks.length,total,scanned,records:N,summary:{maxChi:s.maxChi,chiBand:s.chiBand,lag:s.lagMax,pair:s.pairMax,band:s.band,H:s.H,maxH:s.maxH,unique:s.unique,validationOnes:s.validationOnes},scope:'Public statistical challenge only. No active forgery or root-recovery experiment was performed.'};
}
