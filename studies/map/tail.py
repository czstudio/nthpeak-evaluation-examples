"""Distribution of extra verdicts needed to settle every green library."""
from screen import load,write,survive,val
from math import prod,fsum
data=load()
def extra(n,a,k):
    if n<=k:return [1.]
    alive=float(survive(n,a,k))
    if not alive:return [1.]
    if a==n:return [0.]*(n-k)+[1.]
    pmf=[1-alive]
    for j in range(k,a+1):
        pmf.append(alive*(n-a)/(n-j))
        alive*=(a-j)/(n-j)
    assert abs(fsum(pmf)-1)<1e-12
    return pmf
def add(x,y):
    if len(y)==1:return x
    z=[0.]*(len(x)+len(y)-1)
    for j,p in enumerate(y):
        if p:
            for i,q in enumerate(x):z[i+j]+=p*q
    return z
def quant(pmf,q):
    mass=0
    for i,p in enumerate(pmf):
        mass+=p
        if mass>=q:return i
    raise ValueError(q)
rows=[];bounds=[]
for k in range(295):
    probs=sorted([(float(survive(n,a,k)),n,a) for n,a in data if n>a],reverse=True)
    top,n,a=probs[0];rest=probs[1:]
    bounds.append([k,n,a,*map(val,[100*top,100*min(1,fsum(p for p,_,_ in probs)),100*(1-prod(1-p for p,_,_ in rest))])])
    if k not in (0,5,10,20,42,50,55,75,99,100,120,150,294):continue
    pmf=[1.]
    for n,a in data:pmf=add(pmf,extra(n,a,k))
    assert abs(fsum(pmf)-1)<1e-11
    mean=fsum(i*p for i,p in enumerate(pmf))
    rows.append([k,val(mean),val(100*pmf[0]),*[quant(pmf,q) for q in [.5,.9,.95,.99]],len(pmf)-1])
write('extra','cap mean zero_pct median p90 p95 p99 maximum',rows)
write('bounds','cap leading_n leading_a lower_pct upper_pct independent_without_leader_pct',bounds)
