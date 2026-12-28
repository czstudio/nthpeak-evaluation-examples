"""Independent optimization of the objectives, allowing multiple optima."""
from check import edges,rows,read,check
from collections import Counter
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
check()
ref=[rows[i] for r in read('unique') for i in r.values()]
wordset={r['wording'] for r in ref}
hist=Counter(r['answer'] for r in ref)
answers=sorted({r['answer'] for r in rows.values()})
def solve(mode):
 E=[(x,y) for x,y in edges if mode in ('scenes','unique','free') or x['wording'] in wordset]
 idx={};ii=[];jj=[];hits=[]
 for j,(x,y) in enumerate(E):
  keys=[('s',x['scene']),('s',y['scene'])]
  if mode!='scenes':keys.append(('w',x['wording']))
  for k in keys:ii.append(idx.setdefault(k,len(idx)));jj.append(j)
  hits.append(int(x['guess'] in [x['answer'],y['answer']]))
 A=coo_matrix((np.ones(len(ii)),(ii,jj)),shape=(len(idx),len(E))).tocsc()
 cond=[LinearConstraint(A,0,1)]
 if mode=='balanced':
  ai=[answers.index(x['answer'])for pair in E for x in pair]
  B=coo_matrix((np.ones(len(ai)),(ai,np.repeat(np.arange(len(E)),2))),shape=(len(answers),len(E))).tocsc()
  counts=[hist[x] for x in answers];cond.append(LinearConstraint(B,counts,counts))
 sizes=mode in ['scenes','unique']
 if not sizes:cond.append(LinearConstraint(np.ones((1,len(E))),3322,3322))
 for sign in ([-1] if sizes else [1,-1]):
  c=np.ones(len(E)) if sizes else np.array(hits)
  s=milp(sign*c,integrality=1,bounds=Bounds(0,1),constraints=cond,options={'mip_rel_gap':0.})
  assert s.success and abs(s.fun-s.mip_dual_bound)<1e-6
  tag=mode if sizes else ('' if mode=='free' else mode+'_')+('low' if sign==1 else 'high')
  value=next(r for r in read('panels') if r['panel']==tag)['pairs' if sizes else 'correct']
  assert abs(sign*s.fun-int(value))<1e-6
  print(tag,value,'optimal',flush=True)
 if mode=='balanced':
  rng=np.random.default_rng(20261229)
  import csv
  with open('random.csv','w',newline='') as f:
   w=csv.writer(f,lineterminator='\n');w.writerow(['draw','hits'])
   for i in range(100):
    sol=milp(rng.standard_normal(len(E)),integrality=1,bounds=Bounds(0,1),constraints=cond,options={'mip_rel_gap':0.})
    assert sol.success
    w.writerow([i,int(np.rint(sol.x)@c)])
for mode in ['scenes' ,'unique','free','fixed','balanced']:solve(mode)
