import assert from 'node:assert/strict';
import {H2,remaining,unicity,posterior,binaryChannel,sensitivity,validateCheckpoints} from '../web/public/lab/assets/motion-core.mjs';
assert.equal(H2(0),0);assert.equal(H2(1),0);assert.equal(H2(.5),1);assert.ok(Math.abs(H2(.1)-H2(.9))<1e-12);
for (const n of [0,1,500,1e15,Infinity]) assert.equal(remaining(256,0,n),256);
assert.equal(remaining(256,.1,500),206);assert.equal(remaining(256,1,Infinity),0);assert.equal(unicity(256,0),Infinity);assert.equal(unicity(256,.01),25600);
for (const prior of [.1,.5,.9]) for (const n of [0,1,10,20]) assert.ok(Math.abs(posterior(prior,1,n)-prior)<1e-14);
assert.equal(posterior(.5,4,1),.8);assert.ok(posterior(.5,.25,3)<.02);assert.equal(binaryChannel(.5).mutual,0);assert.equal(binaryChannel(0).mutual,1);assert.equal(binaryChannel(1).mutual,1);
assert.equal(sensitivity(70,10000).pearson,.08);assert.equal(sensitivity(70,Infinity).frequency,0);
assert.deepEqual(validateCheckpoints([{N:1,H:0,lag:null}]),[{N:1,H:0,D0:null,chi:null,lag:null,pair:null,band:null}]);assert.throws(()=>validateCheckpoints([{N:2},{N:2}]),/increase/);assert.throws(()=>validateCheckpoints([{N:1,chi:-2}]),/Invalid/);
assert.throws(()=>H2(1.1));assert.throws(()=>unicity(0,0));
console.log('PASS: entropy, ideal-model invariance, positive redundancy, Bayesian prior invariance, binary channel, sensitivity, and checkpoint contract.');
// Canonical paper prior and the largest named model space.
for (const h of [999.1093, 64*Math.log2(50050), 2152.8865]) {
 for (const n of [0,1,500,100000,5e9,1e15,Infinity]) assert.equal(remaining(h,0,n),h);
 assert.equal(unicity(h,0),Infinity);assert.equal(unicity(h,1),h);assert.equal(unicity(h,h),1);
}
