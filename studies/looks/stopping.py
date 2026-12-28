"""Prospective release at p>0.80. Exact path counts, no simulation."""
from math import comb
from fractions import Fraction as F
from pathlib import Path
import csv
root=Path(__file__).parent
z=F('1.959963984540054')
def cutoff(n,rule):
 # smallest successes rejecting at this look, n+1 if impossible
 for k in range(n,4*n//5,-1):
  if rule=='wilson':
   yes=(5*k-4*n)**2>4*n*z*z
  elif rule=='exact':
   yes=40*sum(comb(n,j)*4**j for j in range(k,n+1))<5**n
  elif rule=='lr':
   yes=9**k >= 40*8**k*2**(n-k)
  if not yes:return k+1
 return 4*n//5+1
def paths(cap,every,rule):
 active=[1]; rows=[]
 for n in range(1,cap+1):
  active=[a+b for a,b in zip([0]+active,active+[0])]
  if n%every and n<cap:continue
  c=cutoff(n,rule); rows.append((n,c,active[c:]))
  active[c:]=[0]*len(active[c:])
 return rows,active
def mass(counts,n,c,p):
 return F(sum(v*p**k*(100-p)**(n-k) for k,v in enumerate(counts,c)),100**n)
with (root/'operating.csv').open('w',newline='') as h:
 w=csv.writer(h,lineterminator='\n');w.writerow(['cap','every','rule','true_percent','release','mean_trials','last_cutoff','positive_mass_looks'])
 for cap in (50,100,200):
  for every in (cap,25,10,1):
   for rule in ('wilson','exact','lr'):
    rows,left=paths(cap,every,rule)
    for p in (70,75,80,85,90,95):
     stops=[(n,mass(a,n,c,p)) for n,c,a in rows]
     q=sum(m for n,m in stops)
     assert q+mass(left,cap,0,p)==1
     if rule=='lr' and p<=80:assert q<=F(1,40)
     w.writerow([cap,every,rule,p,float(q),float(sum(n*m for n,m in stops)+cap*(1-q)),rows[-1][1],sum(m>0 for n,m in stops)])
# Finite horizon: choose the smallest attainable LR cutoff satisfying the null budget.
def boundary(h,n):
 lo,hi=0,n+1
 while lo<hi:
  k=(lo+hi)//2
  if 9**k*h.denominator>=h.numerator*8**k*2**(n-k):hi=k
  else:lo=k+1
 return lo
def curve(h,p):
 a=[1];m=0;et=0;manifest=[]
 for n in range(1,101):
  a=[x+y for x,y in zip([0]+a,a+[0])]
  k=boundary(h,n)
  x=mass(a[k:],n,k,p)
  if x:manifest.append((n,k,float(x)))
  m+=x;et+=x*n
  a[k:]=[0]*len(a[k:])
 assert mass(a,100,0,p)+m==1
 return m,et+100*(1-m),manifest
grid=sorted({F(9**k,8**k*2**(n-k)) for n in range(1,101) for k in range(n+1)})
lo,hi=0,len(grid)-1
while lo<hi:
 j=(lo+hi)//2
 if curve(grid[j],80)[0]<=F(1,40):hi=j
 else:lo=j+1
with (root/'calibration.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['cutoff','exact_ratio','true_percent','release','mean_trials','possible_stops'])
 for h in (grid[lo-1],grid[lo],F(40)):
  for p in (70,75,80,85,90,95):
   m,et,rows=curve(h,p)
   w.writerow([float(h),str(h),p,float(m),float(et),len(rows)])
   if h==grid[lo] and p==80:
    with (root/'first.csv').open('w',newline='') as g:
     v=csv.writer(g,lineterminator='\n');v.writerow(['trial','passes','first_release_mass_at_80']);v.writerows(rows)
assert curve(grid[lo-1],80)[0]>F(1,40)>=curve(grid[lo],80)[0]
