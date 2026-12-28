"""Equivalent physical inputs serialized directly in three units. Standard library."""
import csv,math,sys
from fractions import Fraction as Q
from collections import Counter
from decimal import Decimal as D
from itertools import product
units={'nA':0,'uA':-3,'A':-9}
def render(x,exp):
    return format(D(x.numerator).scaleb(exp)/D(x.denominator),'f')
def policies(r,p,a,q):
    e=abs(p-r)
    return (e<=max(a,q*abs(r)),e<=a+q*abs(r),e<=max(a,q*max(abs(p),abs(r))))
def exact(r,p):
    return policies(r,p,Q(2),Q(1,100))
def trial(r,p,exp):
    rf,pf,af=(float(render(x,exp)) for x in (r,p,Q(2)))
    vals=policies(rf,pf,af,0.01)
    assert vals[2]==math.isclose(pf,rf,abs_tol=af,rel_tol=0.01)
    return vals
res=Counter()
with open('boundaries.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['ref_nA','out_nA','side','offset_nA','exact','nA','uA','A'])
    for ri,side,step in product(range(0,1001),[-1,1],[-1,0,1]):
        r=Q(ri)
        p=r+side*(max(Q(2),r/100)+Q(step,1000))
        truth=exact(r,p)
        assert truth[0]==(step<=0)
        seen=[trial(r,p,e) for e in units.values()]
        code=lambda vals:''.join(str(int(x)) for x in vals)
        w.writerow([ri,render(p,0),side,render(Q(step,1000),0),code(truth),*map(code,seen)])
        for j,name in enumerate(['max','add','sym']):
            hits=[v[j] for v in seen]
            res[name,step,'n']+=1
            res[name,step,'flip']+=len(set(hits))>1
            for unit,v in zip(units,hits):
                res[name,step,unit]+=v!=truth[j]
with open('summary.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['rule','offset_milli_nA','rows','unit_flips','nA_errors','uA_errors','A_errors'])
    for name,step in product(['max','add','sym'],[-1,0,1]):
        w.writerow([name,step,*[res[name,step,k] for k in ['n','flip',*units]]])
