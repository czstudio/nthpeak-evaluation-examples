"""Fixed within-type rates. Reweight questions, not individual sentences."""
from fractions import Fraction as F
from score import load,mark
import csv
data=list(load())
deltas={}
for kind in ['comparison','bridge']:
    diffs=[mark(p,2)[5]-mark(p,1)[5] for _,t,p in data if t==kind]
    deltas[kind]=sum(diffs)/len(diffs)
a,b=deltas['bridge'],deltas['comparison']
print('Tie at comparison share', float(a/(a-b)))
with open('mix.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['comparison_weight','f1_change'])
    for r in [F(1487,7404),a/(a-b),*(F(i,100) for i in range(101))]:
        w.writerow([f'{float(r):.10f}',f'{float((1-r)*a+r*b):.10f}'])
