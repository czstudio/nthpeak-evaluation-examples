"""Exact bounds on the chance that at least t of ten images fail."""
from fractions import Fraction as F
from math import comb
from itertools import combinations
import csv
from pathlib import Path
N=10
p=F(2,25)
xs=range(N+1)
base=[comb(N,k)*p**k*(1-p)**(N-k) for k in xs]
def poly(roots):
    c=[1]
    for r in roots:
        c=[a-r*b for a,b in zip([0]+c,c+[0])]
    return c
def at(c,x):
    return sum(y*x**i for i,y in enumerate(c))
def vertices(d):
    moments=[sum(w*k**i for k,w in enumerate(base)) for i in range(d+1)]
    for support in combinations(xs,d+1):
        weights={}
        for k in support:
            c=poly(x for x in support if x!=k)
            v=sum(a*b for a,b in zip(c,moments))/at(c,k)
            if v<0:break
            if v:weights[k]=v
        else:
            assert all(sum(v*comb(k,j) for k,v in weights.items())==comb(N,j)*p**j for j in range(d+1))
            yield weights
def run():
    rows=[]
    for d in range(1,11):
        vs=list(vertices(d))
        for t in range(1,11):
            def tail(w):return sum((v for k,v in w.items() if k>=t),F())
            for label,opt in [('low',min),('high',max)]:
                w=opt(vs,key=tail)
                rows.append([d,t,label,tail(w),sum(base[t:]),*[w.get(i,0) for i in xs]])
                if t==2:print(d,label,float(tail(w)),w if d<=3 else '')
    with Path(__file__).with_name('bounds.csv').open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['order','threshold','bound','risk','iid',*[f'p{i}' for i in xs]],*rows])
if __name__=='__main__':run()
