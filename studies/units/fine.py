"""A separate off-grid stress test. Use python3 fine.py. No dependencies.
All sources are exact terminating decimals. One step is ulp(float(L in nA)),
expressed in nA, so the physical displacement is shared across units.
"""
from decimal import Decimal as D, getcontext
from math import ulp
import csv
getcontext().prec=100
with open('fine.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['side','steps','rows','flips','nA_errors','uA_errors','A_errors','unanimous_errors'])
 for side in [-1,1]:
  for step in ['0.125','0.25','0.5','1','2','4','8','16','32','64','128','256']:
   count=[0]*5
   for r in range(1001):
    L=max(D(2),D(r)/100)
    distance=L+side*D(step)*D.from_float(ulp(float(L)))
    assert (distance<L)==(side==-1)
    for polarity in [-1,1]:
     x=D(r)+polarity*distance
     assert abs(x-r)==distance
     v=[]
     for e in (0,-3,-9):
      a,b,t=[float(str(D(y).scaleb(e))) for y in (r,x,2)]
      v.append(abs(b-a)<=max(t,.01*a))
     count[0]+=len(set(v))>1
     for j,g in enumerate(v):count[j+1]+=g!=(side==-1)
     count[-1]+=all(g!=(side==-1) for g in v)
   w.writerow([side,step,2002,*count])
assert float('8.0000000000000001')==8
