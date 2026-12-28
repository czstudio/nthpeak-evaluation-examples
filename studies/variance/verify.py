"""Independent checks by pairwise integer differences and decimal grading."""
import csv, math, struct
from decimal import Decimal, getcontext
from itertools import combinations, permutations
from collections import defaultdict

getcontext().prec = 70
def variance(x):
    return Decimal(sum((a-b)**2 for a,b in combinations(x,2))) / len(x)**2

def passed(value, truth):
    return value >= 0 and abs(Decimal.from_float(value).sqrt()-truth.sqrt()) <= Decimal('0.001')

def bits(x):
    return struct.pack('>5d', *x)

c = 2**53
a = [c+i for i in [0,1,2,4,8]]
b = [c+i for i in [0,0,2,4,8]]
assert bits(a) == bits(b)
assert variance(a) == 8 and variance(b) == Decimal('8.96')
assert variance(b).sqrt()-variance(a).sqrt() > Decimal('.002')
with open('twins.csv','w',newline='') as stream:
    w=csv.writer(stream)
    w.writerow(['original_A','original_B','binary64_hex_A','binary64_hex_B'])
    for x,y in zip(a,b): w.writerow([x,y,float(x).hex(),float(y).hex()])
runs=defaultdict(dict)
with open('cases.csv') as f:
    for row in csv.DictReader(f):
        offset=int(row.pop('offset'))
        order=tuple(map(int,row.pop('order').split()))
        assert order not in runs[offset]
        runs[offset][order]={k:float(v) for k,v in row.items()}
assert set(runs)=={0,*(1<<i for i in range(57))}
orders=set(permutations([0,1,2,4,8]))
assert all(set(d)==orders for d in runs.values())
with open('summary.csv') as f: rows=list(csv.DictReader(f))
assert len(rows)==len({(r['offset'],r['method']) for r in rows})==290
for row in rows:
    c=int(row['offset'])
    nums=[c+i for i in (0,1,2,4,8)]
    y=list(map(int,struct.unpack('>5d',bits(nums))))
    assert len(set(y))==int(row['distinct'])
    assert variance(y)==Decimal(row['stored_variance'])
    vs=[r[row['method']] for r in runs[c].values()]
    assert len(set(vs))==int(row['unique_outputs'])
    assert (min(vs),max(vs))==(float(row['min_variance']),float(row['max_variance']))
    assert sum(v<0 for v in vs)==int(row['invalid'])
    for key,target in [('pass_original',nums),('pass_stored',y)]:
        ref=variance(target)
        assert sum(passed(v,ref) for v in vs)==int(row[key])
print('58 offsets, 6960 orders, 34800 variances, both targets checked')
