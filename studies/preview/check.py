"""Independent replay of two-choice effects and weighted threshold probabilities."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from collections import defaultdict
import csv,statistics
here=Path(__file__).parent
table=defaultdict(list)
for a,b,r,*x in list(csv.reader((here/'counts.csv').open()))[1:]:
 u,v,w,z=map(int,x);n=u+v+w+z
 # First item is kept unless the first failed A and the second passed A.
 # Of n(n-1) ordered pairs, zu turn B from failure to success and vw do the reverse.
 d=F(z*u-v*w,n*(n-1)) if n>1 else F(0)
 table[a,b].append((r,n,F(z+v,n),d))
def pc(x):return f'{float(x*100):.6f}'
answers={(a,b,k):rest for a,b,k,*rest in list(csv.reader((here/'results.csv').open()))[1:]}
def threshold(rows,screen):
 # Exhaust the 2^12 pass/fail vectors directly with integer masses.
 probs=[p+screen*d for _,n,p,d in rows]
 masses={0:1}
 denom=1
 for i,p in enumerate(probs):
  masses={m+(x<<i):v*(p.numerator if x else p.denominator-p.numerator) for m,v in masses.items() for x in range(2)}
  denom*=p.denominator
 assert sum(masses.values())==denom
 return F(sum(v for m,v in masses.items() if sum(n for i,(_,n,_,_) in enumerate(rows) if (m>>i)&1)>=400),denom)
if __name__=='__main__':
 drops=[]
 for ab,rows in table.items():
  a,b=ab
  for s in [0,1]:
   p=sum(n*(p+s*d) for r,n,p,d in rows)/500
   gate=threshold(rows,s)
   assert [pc(p),pc(gate)]==answers[a,b,str(s+1)][::2]
  drops.append(sum(n*d for r,n,p,d in rows if r!='django__django')/269)
 print('220 independent gate and mean checks')
 print('excluding Django',*(pc(f(drops)) for f in [min,statistics.mean,max]))
 for r,n,p,d in next(iter(table.values())):print(r,n,pc(p),pc(d),pc(n*d/500))
