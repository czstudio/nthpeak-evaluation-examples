"""Fixed candidate outputs and two scoring contracts specified in decimal units."""
from decimal import Decimal as D
import csv, itertools
rows=list(csv.DictReader(open('boundaries.csv')))
with open('panel.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['reference_nA','low_nA','high_nA','nA','uA','A'])
 for j in range(0,len(rows),6):
    a,b=rows[j+1],rows[j+4]
    w.writerow([a['ref_nA'],a['out_nA'],b['out_nA'],*[a[k][0]+b[k][0] for k in ['nA','uA','A']]])
with open('replay.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['unit','fraction_digits','low_score','high_score','low_exact','high_exact','low_errors','high_errors'])
 for name,e in [('nA',0),('uA',-3),('A',-9)]:
  for digits in [0,1,2,3]:
   scores=[0]*6
   for r in range(1001):
    limit=max(D(2),D(r)/100)
    for i,sign in enumerate([-1,1]):
     p=(r+sign*limit).quantize(D(1).scaleb(-digits))
     true=abs(p-r)<=limit
     ref,val,abs_tol=[float(D(x).scaleb(e)) for x in (r,p,2)]
     pred=abs(val-ref)<=max(abs_tol,.01*ref)
     scores[i]+=pred;scores[2+i]+=true;scores[4+i]+=true!=pred
   w.writerow([name,digits,*scores])
# Estimate observed score shift for a fixed constructed workload, no stochastic model.
assert len(rows)==6006
