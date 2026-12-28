"""Exhaust the small panel. Python 3.10+, standard library."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
from decimal import Decimal as D
from math import comb
with (Path(__file__).parent/'readings.csv').open() as f:
 import csv
 rows=list(csv.DictReader(f))
points=defaultdict(set)
bycase=defaultdict(set)
for r in rows:
 k=int(r['qty']),D(r['price'])
 assert D(r['expected'])==k[0]*k[1]
 assert k not in bycase[r['case']]
 bycase[r['case']].add(k)
 hits=points[k]
 if abs(D(r['observed'])-D(r['expected']))>D('0.0000001'):hits.add(r['case'])
assert len(rows)==882 and len(points)==49 and len(bycase)==18 and all(len(x)==49 for x in bycase.values())
assert points[5,12]==set()
U=set().union(*points.values())
allpoints=sorted(set(points)-{(5,12)})
def coverage(keys):return set().union(*(points[k] for k in keys))
def optimize(keys,target):
 masks={x:sum(1<<i for i,t in enumerate(sorted(target)) if t in points[x]) for x in keys}
 for size in range(1,8):
    dist=Counter()
    win=None
    for g in combinations(keys,size):
        mask=0
        for x in g:mask|=masks[x]
        num=mask.bit_count()
        dist[num]+=1
        if win is None and num==len(target):win=g
    print(size,sorted(dist.items()),'mean',sum(k*v for k,v in dist.items())/sum(dist.values()))
    if win is not None:
        print('first',win)
        return
if __name__=='__main__':
 print('survive',sorted(set(bycase)-U))
 for name in sorted(U):print(name,sum(name in h for h in points.values()))
 for keys in [[(6,12)],[(6,12),(5,13)],[(6,12),(5,13),(6,13)],[k for k in allpoints if k[0]==5 or k[1]==12]]:
    print(len(keys),len(coverage(keys)),sorted(U-coverage(keys)))
 for axis in [False,True]:
    keys=[x for x in allpoints if (not axis or x[0]*x[1]>0)]
    target=coverage(keys)
    print('domain',len(keys),len(target),sorted(U-target))
    optimize(keys,target)
