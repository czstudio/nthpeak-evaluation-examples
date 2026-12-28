"""Independent reverse recursion and SciPy verification."""
from scipy.stats import binom,binomtest
import csv,math
from pathlib import Path
from fractions import Fraction
d=Path(__file__).parent
def read(name):return list(csv.DictReader((d/name).open()))
def back(cap,steps,p):
 v=[0.]*(cap+1);t=[0.]*(cap+1)
 for n in range(cap,0,-1):
  if n in steps:
   for k in range(steps[n],n+1):v[k]=1.;t[k]=0.
  v=[(1-p)*a+p*b for a,b in zip(v,v[1:])]
  t=[1+(1-p)*a+p*b for a,b in zip(t,t[1:])]
 return v[0],t[0]
def verify(r,n,steps):
 q,e=back(n,steps,int(r['true_percent'])/100)
 assert abs(q-float(r['release']))<1e-12 and abs(e-float(r['mean_trials']))<1e-10
def cut(n,rule):
 for k in range(n,0,-1):
  if rule=='lr':ok=(9/8)**k*.5**(n-k)>=40
  elif rule=='exact':ok=binom.sf(k-1,n,.8)<.025
  else:ok=binomtest(k,n).proportion_ci(method='wilson').low>.8
  if not ok:return k+1
 raise AssertionError
from functools import lru_cache
cut=lru_cache(None)(cut)
for r in read('operating.csv'):
 n=int(r['cap']);step=int(r['every'])
 verify(r,n,{i:cut(i,r['rule']) for i in range(step,n+1,step)})
for r in read('calibration.csv'):
 h=Fraction(r['exact_ratio'])
 steps={i:next((k for k in range(i+1) if Fraction(9,8)**k*Fraction(1,2)**(i-k)>=h),i+1) for i in range(1,101)}
 verify(r,100,steps)
print('216 designs at specified rates and 18 calibration rows passed reverse recursion')
def first(steps):
 # Track only reachable pass counts, with forward probability in floats.
 a={0:1.};out=[]
 for n in range(1,max(steps)+1):
  a={k:.8*a.get(k-1,0)+.2*a.get(k,0) for k in range(n+1)}
  h=steps.get(n,n+1)
  q=sum(a.pop(k) for k in range(h,n+1))
  if q:out.append((n,h,q))
 return out
for r in read('operating.csv'):
 n=int(r['cap']);step=int(r['every'])
 s={i:cut(i,r['rule']) for i in range(step,n+1,step)}
 assert s[n]==int(r['last_cutoff']) and len(first(s))==int(r['positive_mass_looks'])
for r in read('matched.csv'):
 s={int(a):int(b) for a,b in (x.split(':') for x in r['steps'].split())}
 assert abs(back(100,s,.8)[0]-float(r['null']))<1e-12
 for p in (85,90):
  q,e=back(100,s,p/100)
  assert abs(q-float(r['power'+str(p)]))<1e-12 and abs(e-float(r['mean'+str(p)]))<1e-10
 def value(n,k):
  rule=r['rule']
  if rule=='score':return Fraction(max(5*k-4*n,0)**2,4*n)
  if rule=='exact':
   return 1/sum(Fraction(math.comb(n,j)*4**j,5**n) for j in range(k,n+1))
  p=int(rule[2:])
  return Fraction(p,80)**k*Fraction(100-p,20)**(n-k)
 h=Fraction(r['threshold'])
 assert all((k>n or value(n,k)>=h) and value(n,k-1)<h for n,k in s.items())
 prev=max(value(n,k-1) for n,k in s.items())
 u={n:k-int(value(n,k-1)==prev) for n,k in s.items()}
 assert abs(back(100,u,.8)[0]-float(r['previous_null']))<1e-12
 assert float(r['null'])<=.025<float(r['previous_null'])
 if r['rule']=='LR90' and r['every']=='1':
  events=first(s);table=read('first.csv')
  assert len(events)==len(table)
  for (n,k,q),line in zip(events,table):
   assert n==int(line['trial']) and k==int(line['passes']) and abs(q-float(line['first_release_mass_at_80']))<1e-12
print('All 20 matched schedules, adjacent cutoffs, operating metadata and first crossings verified.')
