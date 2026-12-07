// Work in log space; never evaluate 2**(-h) for large mathematical spaces.
export function formatLogNumber(log10v,digits=4){
 if(log10v===-Infinity)return '0';
 if(log10v===Infinity)return '∞';
 if(!Number.isFinite(log10v))return '—';
 let exponent=Math.floor(log10v),mantissa=Number((10**(log10v-exponent)).toFixed(digits));
 if(mantissa>=10){mantissa/=10;exponent++;}
 return `${mantissa.toFixed(digits)} × 10^${exponent}`;
}
export function formatUniformGuessProbability(h){return Number.isFinite(h)&&h>=0?formatLogNumber(-h*Math.log10(2)):'—';}
export function formatSpaceCardinality(h){return Number.isFinite(h)&&h>=0?formatLogNumber(h*Math.log10(2)):'—';}
export function formatUnicity(h,d){
 if(!(Number.isFinite(h)&&h>0&&Number.isFinite(d)&&d>=0&&d<=h))return '—';
 if(d===0)return '∞';
 const log=Math.log10(h)-Math.log10(d);
 // Positive D never has symbolic infinite unicity, even if division overflows.
 if(log>=15)return formatLogNumber(log)+' records';
 return (h/d).toLocaleString('en-US',{minimumFractionDigits:4,maximumFractionDigits:4})+' records';
}
export function formatCrossing(h,d){
 if(!(Number.isFinite(h)&&h>0&&Number.isFinite(d)&&d>=0&&d<=h))return '—';
 if(d===0)return 'No finite crossing';
 const u=h/d;
 return Number.isSafeInteger(Math.ceil(u))?Math.ceil(u).toLocaleString('en-US'):'Approximately '+formatLogNumber(Math.log10(h)-Math.log10(d))+' (integer precision unavailable)';
}

// Reject blank, negative, nonfinite and underflowed nonzero inputs. Zero is explicit.
export function parseRedundancy(raw,h){
 const text=String(raw).trim();if(!/^(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(text))return null;
 const d=Number(text),nonzero=/[1-9]/.test(text.split(/[eE]/)[0]);
 return Number.isFinite(h)&&h>0&&Number.isFinite(d)&&d>=0&&d<=h&&!(d===0&&nonzero)?d:null;
}
