"""Calibrate monotone evidence scores at the same 100-task horizon."""
from math import comb
from fractions import Fraction as F
from pathlib import Path
import csv
root=Path(__file__).parent
def scores(n,k):
 tail=sum(comb(n,i)*4**i for i in range(k,n+1))
 yield 'score',F(max(0,5*k-4*n)**2,4*n)
 yield 'exact',F(5**n,tail)
 for q in (85,90,95):yield 'LR'+str(q),F(q**k*(100-q)**(n-k),80**k*20**(n-k))
def risk(steps,p):
 a=[1];risk=et=0;events=[]
 for n in range(1,101):
  a=[x+y for x,y in zip([0]+a,a+[0])]
  if n not in steps:continue
  k=steps[n]
  v=F(sum(a[j]*p**j*(100-p)**(n-j) for j in range(k,n+1)),100**n)
  if v:events.append((n,k,v))
  risk+=v;et+=n*v;a[k:]=[0]*len(a[k:])
 return risk,et+100*(1-risk),events
db={(n,k):dict(scores(n,k)) for n in range(1,101) for k in range(n+1)}
with (root/'matched.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['every','rule','threshold','previous_null','null','power85','mean85','power90','mean90','steps'])
 for every in [100,25,10,1]:
  for rule in db[1,0]:
   grid=sorted({r[rule] for (n,k),r in db.items() if n%every==0})
   def cuts(h):
    return {n:next((k for k in range(n+1) if db[n,k][rule]>=h),n+1) for n in range(every,101,every)}
   lo,hi=0,len(grid)-1
   while lo<hi:
    j=(lo+hi)//2
    if risk(cuts(grid[j]),80)[0]<=F(1,40):hi=j
    else:lo=j+1
   s=cuts(grid[lo]);r=risk(s,80)[0];prev=risk(cuts(grid[lo-1]),80)[0]
   assert prev>F(1,40)>=r
   w.writerow([every,rule,grid[lo],float(prev),float(r),*[float(x) for p in [85,90] for x in risk(s,p)[:2]],' '.join(f'{n}:{k}' for n,k in s.items())])
