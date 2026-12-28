/* Uniform sampling inside fixed quotas, followed by a uniform pooled draw. */
function allocationRisk(sizes, reviews, defects, mode) {
  const N = sizes.reduce((a,b)=>a+b,0);
  if (!sizes.length || sizes.length>30 || sizes.some(x=>!Number.isInteger(x)||x<1) ||
      N>5000 || !Number.isInteger(reviews) || reviews<sizes.length || reviews>N ||
      !Number.isInteger(defects) || defects<1 || defects>N ||
      !['flat','cover','weighted','equal'].includes(mode)) throw Error('invalid plan');
  const q=sizes.map(()=>mode==='flat'?0:1), marks=sizes.map(()=>0);
  if (mode==='weighted'||mode==='equal') {
    for (let k=sizes.length;k<reviews;k++) {
      let best=-1;
      for(let j=0;j<sizes.length;j++) {
        if(q[j]>=sizes[j])continue;
        if(best<0 || (mode==='equal'?q[j]<q[best]:
          sizes[j]*(1+q[best])>sizes[best]*(1+q[j])))best=j;
      }
      q[best]++;
    }
  }
  let miss=1;
  for(let k=0;k<defects;k++) {
    let best=-1;
    for(let j=0;j<sizes.length;j++) {
      if(marks[j]===sizes[j])continue;
      if(best<0 || q[j]*(sizes[best]-marks[best])<q[best]*(sizes[j]-marks[j]))best=j;
    }
    miss*=Math.max(0,1-q[best]/(sizes[best]-marks[best]));
    marks[best]++;
  }
  const remaining=N-q.reduce((a,b)=>a+b,0);
  for(let k=0;k<reviews-N+remaining;k++)miss*=Math.max(0,1-defects/(remaining-k));
  return {detection:1-miss, quotas:q, marks};
}
