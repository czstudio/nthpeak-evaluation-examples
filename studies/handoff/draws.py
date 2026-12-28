"""Exact paired policy comparison on fixed, disjoint queues. No model sampling."""
from math import comb
import csv
from fractions import Fraction as Q
from functools import lru_cache
@lru_cache(None)
def weights(f,p,n):
    w=[comb(f,k)*comb(p,n-k) for k in range(n+1)]
    assert sum(w)==comb(f+p,n)
    assert sum(i*x for i,x in enumerate(w))*(f+p)==n*f*sum(w)
    return w
def compare(f,p,g,q,n,c):
    a=weights(f,p,n-c)
    b=weights(g,q,n)
    denom=sum(a)*sum(b)
    wins=ties=below=0
    for i,x in enumerate(a):
        wins+=x*below
        ties+=x*b[i]
        below+=b[i]
    return Q((n-c)*f,f+p)-Q(n*g,g+q),Q(wins,denom),Q(ties,denom),Q(denom-wins-ties,denom)
rows=list(csv.reader(open('tables.csv')))[1:]
with open('draws.csv','w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['budget','cost']+[m+'_'+ext for m in ['gain','win','tie','loss'] for ext in ['min','max']])
    for n in [10,25,50,100,200]:
        for cost in range(n+1):
            results=[compare(u,c,o,b,n,cost) for _,o,u,_,b,c in (map(int,r[:6]) for r in rows)]
            assert all(sum(r[1:])==1 for r in results)
            bounds=[format(float(fn(x)),'.10f') for x in zip(*results) for fn in (min,max)]
            w.writerow([n,cost,*bounds])
            if cost in [0,13,15,17] and n in [10,100]:print(n,cost,*bounds)
