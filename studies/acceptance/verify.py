"""Independent checks by dynamic programming and an alternative thinning order."""
import csv
from math import comb,prod
from fractions import Fraction as F
from pathlib import Path
from sampling import quotas,worst
with (Path(__file__).parent/'sizes.csv').open() as f:
 sizes=[int(row['n']) for row in csv.DictReader(f)]
N,H=sum(sizes),len(sizes)
def reference_quotas(mode,t):
 if mode=='flat':return [0]*H
 if mode=='cover':return [1]*H
 # Sort the whole list of future awards, instead of assigning them iteratively.
 slots=sorted([(F(k,n) if mode=='weighted' else F(k),i)
               for i,n in enumerate(sizes) for k in range(2,n+1)])
 seats=[1]*H
 for _,i in slots[:t-H]:seats[i]+=1
 return seats
from contract import accept,find

def dp(q,D,t):
 # For each attainable defect count store the maximum number of clean samples.
 best=[1]+[0]*D
 for n,k in zip(sizes,q):
  best=[max(best[a-j]*comb(n-j,k) for j in range(min(n,a)+1)) for a in range(D+1)]
 denom=prod(comb(n,k) for n,k in zip(sizes,q))
 # Equivalently put all D marks into the positions left after the pooled draw.
 return F(best[D],denom)*F(comb(N-t,D),comb(N-sum(q),D)) if D<=N-sum(q) else F(0)
for m in ('flat','equal','weighted','cover'):
 for t in range(H,N+1):
  q=quotas(t,m)
  assert q==reference_quotas(m,t)
  assert sum(q)==dict(flat=0,cover=H,equal=t,weighted=t)[m] and all(0<=k<=n for k,n in zip(q,sizes))
  d,p=worst(q,25,t)
  assert sum(d)==25 and all(a<=n for a,n in zip(d,sizes))
  assert p==dp(q,25,t),(m,t)
print('1956 worst cases match the independent dynamic program')
def alt(n,D,c,s):
 # Mark detectable defects before drawing, then sample positions of the marks.
 result=F()
 for m in ([D] if s==1 else range(D+1)):
  detected=comb(D,m)*s**m*(1-s)**(D-m)
  ok=sum(comb(n,j)*comb(N-n,m-j) for j in range(min(c,m,n)+1))
  result+=detected*F(ok,comb(N,m))
 return result
for s in (F(1),F(4,5)):
 n,c=find(s)
 for d in (5,25):
  for t in [0,56,60,139,n-1,n,250,500]:
   for limit in range(6):
    assert accept(t,d,limit,s)==alt(t,d,limit,s)
 for t in range(1,n+1):
  for limit in range(6):
   if alt(t,5,limit,s)>=F(19,20) and alt(t,25,limit,s)<=F(1,20):
    assert t==n
 assert alt(n,5,c,s)>=F(19,20) and alt(n,25,c,s)<=F(1,20)
 print('minimum fixed sample',s,n,c)
