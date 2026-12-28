"""Risk across independently randomized libraries, computed from survival recursion."""
from screen import load,write,val,F
from math import prod
import csv
data=load()
q=[F(1)]*150
effort=F()
summary=list(csv.DictReader(open('screen.csv')))
rows=[]
for k in range(295):
    r=summary[k]
    assert int(r['cap'])==k and val(sum(q))==float(r['green']) and val(effort)==float(r['inspected'])
    miss=[float(x) for x,(n,a) in zip(q,data) if a<n]
    # Coefficients of product [(1-p) + p z], in ascending degree.
    dist=[1.]
    for p in miss:
        if p==0:continue
        dist=[u*(1-p)+v*p for u,v in zip(dist+[0.],[0.]+dist)]
    assert abs(sum(dist)-1)<1e-11 and abs(dist[0]-prod(1-x for x in miss))<1e-11
    assert abs(sum(i*x for i,x in enumerate(dist))-sum(miss))<1e-10
    rows.append([k,val(100*(1-dist[0])),val(100*sum(dist[2:])),val(100*sum(p*7/(7+j) for j,p in enumerate(dist))),val(100*max(miss))])
    for i,(n,a) in enumerate(data):
        if k<n:
            effort+=q[i]
            q[i]*=F(max(0,a-k),n-k)
assert val(effort)==val(sum(n if n==a else F(n+1,n-a+1) for n,a in data))
write('batch','cap any_false_pct two_plus_false_pct mean_complete_fraction_pct worst_single_false_pct',rows)
