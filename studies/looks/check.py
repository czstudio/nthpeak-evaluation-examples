"""Independent reverse recursion and SciPy verification."""
from scipy.stats import binom,binomtest
import csv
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
