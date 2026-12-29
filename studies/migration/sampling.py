"""Exact iid coverage by visited-mask recursion, checked by inclusion-exclusion."""
from sweep import *
from fractions import Fraction as F
from math import comb
rows=[]
for name,weights in [('uniform',[1]*8),('front_loaded',[16,8,4,2,1,1,1,1]),('absent_tail',[1]*6+[0,0])]:
 total=sum(weights);counts={0:1};distribution=Counter()
 for t in range(1,501):
  new=Counter()
  for mask0,n in counts.items():
   for i,w in enumerate(weights):
    if w:new[mask0|1<<i]+=n*w
  counts=new
  if t<=40 or t in [50,64,80,100,128,200,300,400,500]:
   denom=total**t
   assert sum(counts.values())==denom
   for kind in ['one_move','bijection','one_wrong']:
    def sufficient(m):
     holes=255^m
     if kind=='one_move':return (holes & (holes>>1))==0
     return holes.bit_count()<=(kind=='bijection')
    p=F(sum(n for m,n in counts.items() if sufficient(m)),denom)
    if name=='uniform' and t<=40:
     ways=0
     for k in range(1,9):
      onto=sum((-1)**j*comb(k,j)*(k-j)**t for j in range(k+1))
      good=comb(k+1,8-k) if kind=='one_move' else (comb(8,k) if k>=(7 if kind=='bijection' else 8) else 0)
      ways+=onto*good
     assert p==F(ways,8**t)
    rows.append([name,t,kind,f'{float(p):.10f}'])
write('sampling','distribution draws family coverage',rows)
