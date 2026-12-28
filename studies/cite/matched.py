"""Compare question types inside identical paragraph length and mark-count strata."""
import csv
from collections import defaultdict
from fractions import Fraction as F
from score import load,mark

groups=defaultdict(lambda:defaultdict(list))
for uid,t,pair in load():
    key=tuple(sorted((n,len(ids)) for n,ids in pair))
    groups[key][t].append(pair)
with open('matched.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['n1','g1','n2','g2','bridge','comparison','weight','bridge_first','comparison_first','random_first','bridge_change','comparison_change'])
    rows=[]
    for key,group in sorted(groups.items()):
        if len(group)<2:continue
        a,b=group['bridge'],group['comparison']
        r=mark(a[0],1)[7]
        def avg(x,k):return sum(mark(p,k)[5] for p in x)/len(x)
        x,y=avg(a,1),avg(b,1)
        metrics=[x,y,r,avg(a,2)-x,avg(b,2)-y]
        weight=min(len(a),len(b))
        rows.append([weight,*metrics])
        w.writerow([*key[0],*key[1],len(a),len(b),weight,*[f'{float(v):.10f}' for v in metrics]])
print('Shared strata:',len(rows),'weight:',sum(r[0] for r in rows))
for j in range(1,6):print(float(sum(r[0]*r[j] for r in rows)/sum(r[0] for r in rows)))
