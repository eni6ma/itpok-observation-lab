// Mathematical inventory from the supplied original ITPoK paper specification.
// These are space capacities. Uniformity and independence are assumptions, not log measurements.
const sumLog2 = values => values.reduce((sum, value) => sum + Math.log2(value), 0);
const canonical = 64 * Math.log2(50050);
const bijection = sumLog2(Array.from({length:70}, (_,i)=>i+1));
const masks = 134 * Math.log2(70);
const row = (id,label,bits,category,equation,description) => Object.freeze({id,label,bits,category,equation,description});
export const ENTROPY_PRESETS = Object.freeze([
 row('aes-128','AES-128 (comparison)',128,'comparison','2^128','Uniform AES key-space reference; not a Rosario–Wang credential or an equivalence of attack resistance.'),
 row('aes-256','AES-256 (comparison)',256,'comparison','2^256','Uniform AES key-space reference; not a Rosario–Wang credential or an equivalence of attack resistance.'),
 row('response-domain','ITPoK response domain',64*Math.log2(70),'response','70^64','Blind single-word guessing exponent in the stated legacy one-attempt experiment; not enrolled-root entropy.'),
 row('ideal-masks','Ideal masks, one event',masks,'randomness','70^134','Fresh per-event ideal mask space, not a persistent credential.'),
 row('credential-no-padding','Credential K, padding excluded',64*Math.log2(50000),'credential','50,000^64','Ordered rank choices with padding excluded, under the uniform prior.'),
 row('credential-distinct','Credential K, distinct ranks',sumLog2(Array.from({length:64},(_,i)=>50050-i)),'credential','(50,050)_64','Falling factorial: ordered distinct ranks; uniform prior.'),
 row('credential-canonical','Canonical credential K',canonical,'credential','50,050^64','Default uniform prior, equation (7) in the supplied specification.'),
 row('private-bijection','Private bijection d',bijection,'permutation','70!','Permutation capacity; not the root alone.'),
 row('static-joint','Static (K,d)',canonical+bijection,'joint','50,050^64 × 70!','Joint capacity assuming independent uniform credential and bijection.'),
 row('static-plus-masks','Static plus ideal event masks',canonical+bijection+masks,'joint-event','50,050^64 × 70! × 70^134','Combined static and single-event capacity assuming independent uniform factors; not persistent root entropy.')
]);
export const DEFAULT_PRESET='credential-canonical';
export const DEFAULT_ENTROPY=ENTROPY_PRESETS.find(p=>p.id===DEFAULT_PRESET).bits;
export const MAX_ENTROPY=2152.8865;
export const MIN_ENTROPY=0.0001;
export const CATALOG_CAPACITY=799084.77;
export const formatBits = n => Number.isFinite(n)?n.toLocaleString('en-US',{minimumFractionDigits:4,maximumFractionDigits:4}):'—';
export const presetById=id=>ENTROPY_PRESETS.find(p=>p.id===id);
export function validEntropy(h){return Number.isFinite(h)&&h>=MIN_ENTROPY&&h<=MAX_ENTROPY;}
export function validRedundancy(h,d){return validEntropy(h)&&Number.isFinite(d)&&d>=0&&d<=h;}
