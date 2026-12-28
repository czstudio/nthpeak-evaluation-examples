import numpy as np, csv
from scipy.stats import hypergeom
tables=np.array([list(map(int,r[:6])) for r in list(csv.reader(open('tables.csv')))[1:]])
_,o,u,_,b,c=tables.T
with open('draws.csv') as f:
 rows=list(csv.reader(f))[1:]
for n in [10,25,50,100,200]:
 k=np.arange(n+1)
 p=hypergeom.pmf(k,(o+b)[:,None],o[:,None],n)
 for cost in sorted({0,1,n//2,n, min(n,13),min(n,15),min(n,17)}):
  q=hypergeom.pmf(k,(u+c)[:,None],u[:,None],n-cost)
  vals=[(q-p)@k,(q*(p.cumsum(1)-p)).sum(1),(q*p).sum(1),(p*(q.cumsum(1)-q)).sum(1)]
  exp=next(r[2:] for r in rows if r[:2]==[str(n),str(cost)])
  np.testing.assert_allclose([v for a in vals for v in (a.min(),a.max())],list(map(float,exp)),rtol=0,atol=6e-11)
print('Independent SciPy check passed')
