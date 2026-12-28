"""Descriptive resampling of annotated-title components and individual questions."""
import csv, random
from collections import defaultdict
from score import load,mark
with open('clusters.csv') as f:ids={r['id']:r['component'] for r in csv.DictReader(f)}
delta={i:float(mark(p,2)[5]-mark(p,1)[5]) for i,t,p in load()}
assert ids.keys()==delta.keys()
with open('resample.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['unit','groups','largest','draws','low','median','high','nonpositive'])
    for label in ('question','component'):
        groups=defaultdict(list)
        for i,d in delta.items():groups[i if label=='question' else ids[i]].append(d)
        blocks=[(sum(x),len(x)) for x in groups.values()]
        rng=random.Random(217)
        result=[]
        for _ in range(2000):
            total=n=0
            for v,size in rng.choices(blocks,k=len(blocks)):
                total+=v
                n+=size
            result.append(total/n)
        result.sort()
        w.writerow([label,len(blocks),max(n for v,n in blocks),len(result),*[f'{result[j]:.9f}' for j in (49,999,1949)],sum(v<=0 for v in result)])
