"""Enumerate integer tables consistent with SWE-CoWork v1, Fig. 8a and §6.3.4.
The unit is a tested requirement. Conventional nearest percentage point.
"""
from fractions import Fraction as F
from itertools import product
from csv import writer

def match(x,n,r):
    return (2*r-1)*n <= 200*x < (2*r+1)*n

def rows(n,d,rates):
    for o in range(n-d+1):
        row=(d,o,n-d-o)
        if all(match(x,n,r) for x,r in zip(row,rates)):
            yield row

failed=list(rows(922,255,(28,35,37)))
passed=list(rows(1477,826-255,(39,34,27)))
tables=list(product(failed,passed))
assert tables
def metrics(f,p):
    d,o,u=f
    a,b,c=p
    return dict(break_even=F(u*(o+b),o*(u+c)),missed=d+u,flagged=o,omitted=u,flags_reviewed=o+b,
        flag_precision=F(o,o+b),silent_risk=F(u,u+c),done_risk=F(d,d+a),
        flag_recall=F(o,922),silent_gain_per_100=100*(F(u,u+c)-F(o,o+b)),
        done_vs_random=100*(F(922,2399)-F(d,d+a)),
        best_826=F(826*u,u+c) if u+c>=826 else u+(826-u-c)*F(o,o+b),
        flags_first_826=o+(826-o-b)*F(u,u+c) if o+b<=826 else F(826*o,o+b))
with open('tables.csv','w') as out:
    w=writer(out)
    w.writerow(['fail_done','fail_open','fail_silent','pass_done','pass_open','pass_silent',*metrics(*tables[0])])
    for f,p in tables:
        m=metrics(f,p)
        assert m['silent_risk']>m['flag_precision']>m['done_risk']
        w.writerow([*f,*p,*m.values()])
print(len(failed),len(passed),len(tables))
for k in metrics(*tables[0]):
    v=[metrics(*t)[k] for t in tables]
    print(k,float(min(v)),float(max(v)))
for name,fn in [('paired_gain',lambda m:m['best_826']-m['flags_first_826']),('setup_slots_100',lambda m:100-100/m['break_even'])]:
    vals=[fn(metrics(*t)) for t in tables]
    print(name,float(min(vals)),float(max(vals)))
gain=[100*(metrics(*t)['flag_precision']-F(922,2399)) for t in tables]
print('open_vs_random_per_100',float(min(gain)),float(max(gain)))
