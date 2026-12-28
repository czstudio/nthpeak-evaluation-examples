import fs from 'node:fs';
import assert from 'node:assert/strict';
const lines=fs.readFileSync('boundaries.csv','utf8').trim().split(/\r?\n/).slice(1);
assert.equal(lines.length,6006);
const count=new Map(); const seen=new Set();
let sample;
for (const line of lines){
 const [ref,out,sign,off,truth,...v]=line.split(',');
 const r=+ref*1000,delta=Math.round(+off*1000),abs=Math.max(2000,r/100),p=r+(+sign)*(abs+delta);
 assert.equal(+out,p/1000);
 assert.ok(Math.abs(delta)<=1 && Math.abs(+sign)===1 && r>=0 && r<=1000000 && r%1000===0);
 seen.add([r,sign,delta].join('/'));
 const bits=(...args)=>args.map(Number).join('');
 const d=100*Math.abs(p-r);
 assert.equal(truth,bits(d<=Math.max(200000,r),d<=200000+r,d<=Math.max(200000,r,Math.abs(p))));
 const computed=[1000,1e6,1e12].map(div=>{
   const a=2000/div,x=r/div,y=p/div,e=Math.abs(x-y);
   return bits(e<=Math.max(a,.01*x),e<=a+.01*x,e<=Math.max(a,.01*Math.max(x,Math.abs(y))));
 });
 assert.deepEqual(v,computed);
 if(new Set(v.map(s=>s[0])).size>1){
    sample??=line;
    count.set(delta,(count.get(delta)||0)+1);
 }
}
assert.equal(seen.size,6006);
assert.deepEqual([...count],[[0,1551]]);
console.log('Verified in JavaScript with integer reference in picoamperes',seen.size,'rows. First flip:',sample);
