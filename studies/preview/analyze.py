"""Exact expectations and threshold probabilities from repository contingency tables."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,prod
import csv,collections,statistics
root=Path(__file__).resolve().parent
pairs=collections.defaultdict(list)
for a,b,repo,*cells in list(csv.reader((root/'counts.csv').open()))[1:]:
 pairs[a,b].append((repo,*map(int,cells)))
def chance(weights,cut=400):
 # Integer convolution of independent yes/no results, in issue-count units.
 dist={0:1}
 for n,p in weights:
  out=collections.defaultdict(int)
  for x,f in dist.items():
   out[x]+=f*(p.denominator-p.numerator)
   out[x+n]+=f*p.numerator
  dist=out
 return F(sum(v for k,v in dist.items() if k>=cut),sum(dist.values()))
def score(row,k):
 repo,u,v,w,z=row
 n=u+v+w+z
 a=w+z
 b=v+z
 # Uniform k-subset, then uniform among A successes if possible.
 miss=F(comb(n-a,min(k,n)),comb(n,min(k,n)))
 p=(1-miss)*F(z,a or 1)+miss*F(v,n-a or 1)
 return n,p
def stats(rows,k):
 vals=[score(r,k) for r in rows]
 return [sum(n*p for n,p in vals)/500,sum(p for n,p in vals)/12,chance(vals)]
def pct(x):return f'{float(x*100):.6f}'
if __name__=='__main__':
 assert len(pairs)==110
 with (root/'results.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow('screen buyer choices weighted_pct equal_repo_pct reach80_pct lift_pp'.split())
  for (a,b),rows in pairs.items():
   assert len(rows)==12 and sum(sum(r[1:]) for r in rows)==500
   base=stats(rows,1)[0]
   for k in (1,2,3,5):
    v=stats(rows,k)
    w.writerow([a,b,k,*map(pct,v),pct(v[0]-base)])
 for k in (1,2,3,5):
  vals={ab:stats(r,k)[0]-stats(r,1)[0] for ab,r in pairs.items()}
  gates=[stats(r,k)[2] for r in pairs.values()]
  print(k,'min median mean max',*[pct(fn(vals.values())) for fn in (min,statistics.median,statistics.mean,max)],'gate avg',pct(statistics.mean(gates)),'positive',sum(v>0 for v in vals.values()))
  if k==2:
   assert all(x==vals[b,a] for (a,b),x in vals.items())
   print('ends',min(vals,key=vals.get),max(vals,key=vals.get))
