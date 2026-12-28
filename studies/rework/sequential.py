"""Price early stopping. Only a failed check ends a pilot before its cap."""
import csv
from fractions import Fraction as F
from bounds import vertices,independent,metrics,clean
from decision import gain
laws={'V%02d'%i:p for i,p in enumerate(vertices())}
laws['independent']=independent()
with open('early.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['cap','A','independent','B','min_gain','max_gain','min_law','max_law'])
    for r in range(11):
        results={}
        for name,p in laws.items():
            probes=sum(sum(pk*clean(k,j) for k,pk in enumerate(p)) for j in range(r))
            results[name]=gain(p,r,0)-20*probes
        lo=min(results,key=results.get);hi=max(results,key=results.get)
        w.writerow([r,results['V14'],results['independent'],results['V21'],results[lo],results[hi],lo,hi])
