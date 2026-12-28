const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const here=__dirname+'/';
const context={};
vm.runInNewContext(fs.readFileSync(here+'calculator.js','utf8'),context);
const sizes=fs.readFileSync(here+'sizes.csv','utf8').trim().split('\n').slice(1).map(x=>+x.split(',')[1]);
const rows=fs.readFileSync(here+'frontier.csv','utf8').trim().split('\n').slice(1);
for(const line of rows){
 const [m,t,p,a,...d]=line.split(',');
 const r=context.allocationRisk(sizes,+t,25,m);
 assert(Math.abs(r.detection-(+a))<1e-12);
 assert.equal(r.marks.join(','),d.join(','));
}
assert.equal(rows.length,1956);
for (const m of ['flat','cover','weighted','equal']){
 assert.equal(context.allocationRisk([4,2],6,1,m).detection,1);
 assert.throws(()=>context.allocationRisk([1,0],2,1,m));
}
console.log('Browser calculation matches all 1,956 exact reference rows.');
