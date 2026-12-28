from itertools import product
from fractions import Fraction as F
from random import Random
from exact import test,read
rng=Random(42)
for i in range(100):
 rows=[]
 for j in range(rng.randrange(1,5)):
  n=rng.randrange(1,12)
  m=rng.randrange(min(n,3)+1)
  a=rng.randrange(m+1)
  rows.append((n,a,m-a))
 for weighted in (True,False):
  obs=sum(F(a-b,n if weighted else 1) for n,a,b in rows)
  weights=[F(1,n if weighted else 1) for n,a,b in rows for _ in range(a+b)]
  tails=sum(abs(sum(v*w for v,w in zip(signs,weights)))>=abs(obs) for signs in product([-1,1],repeat=len(weights)))
  assert test(rows,weighted)[1:3]==(tails,2**len(weights))
print('200 exhaustive comparisons passed')
data=read()
for drop in [None,*data]:
 rows=[v for k,v in data.items() if k!=drop]
 for w in (False,True):
  gap,num,den,p=test(rows,w)
  assert 0<=num<=den and 0<=p<=1
print('26 rows checked')
