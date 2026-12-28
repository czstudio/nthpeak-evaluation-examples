"""Finite lot detection exercise. Python 3.10+, standard library only."""
from pathlib import Path
from math import comb,prod
from fractions import Fraction as F
import csv
root=Path(__file__).resolve().parent
with (root/'sizes.csv').open() as f:
 rows=list(csv.DictReader(f))
names=[r['repository'] for r in rows]
sizes=[int(r['n']) for r in rows]
N=sum(sizes)
H=len(sizes)
assert (N,H)==(500,12)

def miss(n,d,t):
 """Uniform sample of t from n containing d marked records."""
 return F(comb(n-d,t),comb(n,t))

def quotas(t,mode):
 if mode=='flat':return [0]*H
 q=[1]*H
 if mode=='cover':return q
 for _ in range(t-H):
  pool=[i for i,n in enumerate(sizes) if q[i]<n]
  if mode=='equal':i=min(pool,key=lambda i:(q[i],i))
  elif mode=='weighted':i=max(pool,key=lambda i:F(sizes[i],q[i]+1))
  else:raise ValueError(mode)
  q[i]+=1
 return q

def probability(q,d,t):
 # Independent uniform draws within families, then a uniform draw from all remaining IDs.
 return prod(miss(n,a,b) for n,a,b in zip(sizes,d,q))*miss(N-sum(q),sum(d),t-sum(q)) if sum(d)<=N-sum(q) else F(0)

def worst(q,D,t):
 d=[0]*H
 for _ in range(D):
  i=max((j for j,n in enumerate(sizes) if d[j]<n),
        key=lambda j:F(sizes[j]-d[j]-q[j],sizes[j]-d[j]))
  d[i]+=1
 return d,probability(q,d,t)

def save(name,header,data):
 with (root/name).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header);w.writerows(data)
if __name__=='__main__':
 out=[];plans=[];limits=[]
 for m in ['flat','cover','weighted','equal']:
  for t in range(12,501):
   q=quotas(t,m)
   if t==60:plans.append([m,t-sum(q),*q])
   d,p=worst(q,25,t)
   out.append([m,t,float(p),float(1-p),*d])
   if p<=F(1,20) and not any(row[0]==m for row in limits):
    limits.append([m,t,float(p)])
 save('plans.csv',['design','pooled_draws',*names],plans)
 save('frontier.csv',['design','reviews','max_miss','min_detection',*names],out)
 save('thresholds.csv',['design','first_reviews_at_95','max_miss'],limits)
 for row in plans:
  m,_,*q=row
  print(m,q)
  for D in (1,5,10,25,50):
   d,p=worst(q,D,60);print(D,d,round(float(1-p),6))
 print(limits)
