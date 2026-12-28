"""Recheck all random baselines from the hypergeometric hit distributions."""
import csv, math
from functools import lru_cache
@lru_cache(None)
def hits(n,g,k):
    m=min(n,k)
    counts=[math.comb(g,i)*math.comb(n-g,m-i) if i<=m else 0 for i in range(g+1)]
    assert sum(counts)==math.comb(n,m)
    return [v/sum(counts) for v in counts]
with open('positions.csv') as f:
    data=[(r['kind'],[(int(r['n'+j]),len(r['positions'+j].split())) for j in '12']) for r in csv.DictReader(f) if r['valid']=='1']
with open('budgets.csv') as f:
    for row in csv.DictReader(f):
        k=int(row['k'])
        full=f1=0
        nrows=0
        for t,p in data:
            if row['kind'] not in ('all',t):continue
            a,b=[hits(n,g,k) for n,g in p]
            full+=a[-1]*b[-1]
            den=sum(min(n,k)+g for n,g in p)
            f1+=sum((i+j)*2*x*y/den for i,x in enumerate(a) for j,y in enumerate(b))
            nrows+=1
        for value,key in [(full,'random_complete'),(f1,'random_f1')]:
            assert abs(value/nrows-float(row[key]))<1e-9
print('All 36 random baseline pairs match')
