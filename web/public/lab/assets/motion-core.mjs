// Public educational mathematics. No dependency on the recorder, log or private state.
export const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
export const H2=p=>{if(!Number.isFinite(p)||p<0||p>1)throw new RangeError('Probability must be in [0,1]');return p===0||p===1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p)};
export function remaining(h,d,n){if(!Number.isFinite(h)||h<=0||!Number.isFinite(d)||d<0||!(n>=0))throw new RangeError('Invalid model input');return d===0?h:n===Infinity?0:Math.max(0,h-d*n)}
export function unicity(h,d){if(!Number.isFinite(h)||h<=0||!Number.isFinite(d)||d<0)throw new RangeError('Invalid model input');return d===0?Infinity:h/d}
// Independent repetitions of the same outcome, conditional on a binary root.
export function posterior(prior,ratio,count){if(!(prior>0&&prior<1)||!Number.isFinite(ratio)||ratio<=0||!Number.isFinite(count)||count<0)throw new RangeError('Invalid Bayesian model input');const z=Math.log(prior/(1-prior))+count*Math.log(ratio);return z>=0?1/(1+Math.exp(-z)):Math.exp(z)/(1+Math.exp(z))}
export function binaryChannel(error){const h=H2(error);return {conditional:h,mutual:1-h};}
export function sensitivity(q,n){if(!Number.isFinite(q)||q<2||!(n>0))throw new RangeError('Invalid sensitivity input');return {pearson:8/Math.sqrt(n),frequency:Math.sqrt(q/n)}}
export function validateCheckpoints(history){if(!Array.isArray(history))throw new TypeError('Missing checkpoint history');let previous=0;return history.map(row=>{if(!Number.isSafeInteger(row.N)||row.N<=previous)throw new RangeError('Checkpoint counts must increase');previous=row.N;const clean={N:row.N};for(const key of ['H','D0','chi','lag','pair','band']){const v=row[key];if(v!==null&&v!==undefined&&(!Number.isFinite(v)||v<0))throw new RangeError('Invalid checkpoint '+key);clean[key]=v??null;}return clean;});}
export const range=(start,end,n=121)=>Array.from({length:n},(_,i)=>start+(end-start)*i/(n-1));
