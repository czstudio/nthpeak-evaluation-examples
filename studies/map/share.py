"""Use the same fraction of each library instead of the same cap."""
from screen import load,write,val,survive,F
from math import prod
data=load()
cache={}
for n,a in data:
    reads=F()
    for k in range(n+1):
        q=survive(n,a,k)
        cache[n,a,k]=(q,reads)
        reads+=q
rows=[]
for percent in range(101):
    picks=[cache[n,a,(n*percent+99)//100] for n,a in data]
    green=sum(x for x,_ in picks)
    miss=[float(x) for (x,_),(n,a) in zip(picks,data) if n>a]
    rows.append([percent,val(sum(y for _,y in picks)),val(700/green),val(100*(1-prod(1-x for x in miss))),val(100*max(miss)),val(100*min(1,sum(miss)))])
write('share','percent inspected complete_given_green_pct any_false_pct worst_single_pct upper_pct',rows)
