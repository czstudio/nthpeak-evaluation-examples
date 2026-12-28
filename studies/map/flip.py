"""Change one feature verdict at a time in each library with 0–3 misses."""
from screen import load,survive,write,val
from math import prod
data=load()
def risk(group,k):
    return 1-prod(1-float(survive(n,a,k)) for n,a in group if n>a)
def cross(group):
    lo,hi=0,294
    while hi-lo>1:
        mid=(hi+lo)//2
        if risk(group,mid)<.05:hi=mid
        else:lo=mid
    assert risk(group,hi-1)>=.05>risk(group,hi)
    return hi
rows=[]
for i,(n,a) in enumerate(data):
    if n-a>3:continue
    for delta in (-1,1):
        if not 0<=a+delta<=n:continue
        group=data[:i]+[(n,a+delta)]+data[i+1:]
        rows.append([n,n-a,n-a-delta,a if delta<0 else n-a,sum(x==y for x,y in group),val(100*risk(group,100)),cross(group)])
write('flip','graded before_failed after_failed possible_single_flips complete risk_at_100_pct first_cap_below_5',rows)
