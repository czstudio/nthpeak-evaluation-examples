"""Check the recurrence independently against explicit sets and factorial moments."""
from itertools import combinations,product
from collections import Counter
from math import comb
from replay import histogram
from csv import DictReader
from pathlib import Path
choices=list(map(set,combinations(range(12),2)))
joint={0,1}
observed=Counter(len(joint-a-b-c) for a,b,c in product(choices,repeat=3))
assert observed==histogram(12,2)
with Path(__file__).with_name('alignments.csv').open() as f:
    for r in DictReader(f):
        k=int(r['joint_only_failures'])
        assert observed[k]==int(r['assignments_fixed_joint'])
        assert observed[k]*66==int(r['assignments_all'])
for n in (8,12,24,48):
    for d in range(1,n):
        h=histogram(n,d)
        for j in range(d+1):
            assert sum(comb(k,j)*v for k,v in h.items())==comb(d,j)*comb(n-j,d)**3
print('Direct enumeration and moment checks across 88 settings passed.')
