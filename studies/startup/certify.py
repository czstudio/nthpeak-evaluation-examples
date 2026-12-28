"""Exact pointwise dual certificates and exhaustive subset checks."""
from bounds import F,comb,poly,at,combinations,xs,p,base
from pathlib import Path
import csv,math
root=Path(__file__).parent
def certify(w,d,t,sign):
    support=[k for k in xs if w[k]]
    for extra in combinations([k for k in xs if not w[k]],d+1-len(support)):
        nodes=support+list(extra)
        q=[F(0)]*(d+1)
        for k in nodes:
            if k<t:continue
            c=poly(x for x in nodes if x!=k)
            q=[a+F(b,at(c,k)) for a,b in zip(q,c)]
        if all(sign*(at(q,k)-int(k>=t))>=0 for k in xs):
            assert sum(at(q,k)*base[k] for k in xs)==sum(w[t:])
            return q
    raise AssertionError('missing certificate')
def patterns(w,d):
    unit=[v/comb(10,k) for k,v in enumerate(w)]
    scale=math.lcm(*(x.denominator for x in unit),25**d)
    freq=[int(unit[m.bit_count()]*scale) for m in range(1024)]
    for j in range(10):
        for m in range(1024):
            if not m&(1<<j):freq[m]+=freq[m|(1<<j)]
    for m,n in enumerate(freq):
        if m.bit_count()<=d:assert n==scale*p**m.bit_count()
with (root/'certificates.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['order','threshold','bound',*[f'c{i}' for i in xs]])
    for r in csv.DictReader((root/'bounds.csv').open()):
        d,t=int(r['order']),int(r['threshold'])
        w=[F(r[f'p{i}']) for i in xs]
        patterns(w,d)
        q=certify(w,d,t,1 if r['bound']=='high' else -1)
        out.writerow([d,t,r['bound'],*q,*([0]*(10-d))])
print('All 200 witnesses and dual certificates verified')
