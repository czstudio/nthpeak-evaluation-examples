"""Independent bounds by overlap inequalities and verification of binary records."""
from collections import defaultdict
import csv
rows=list(csv.DictReader(open('gain_bounds.csv')))
assert len(rows)==33
for i,r in enumerate(rows):
    assert list(map(int,r.values()))==[i,max(0,18-min(30,i)),23+min(32,i),0,5+min(30,i)]
cases=defaultdict(list)
for r in list(csv.reader(open('witness.csv')))[1:]:cases[r[0]].append(tuple(map(int,r[2:])))
assert len(cases)==8
for name,data in cases.items():
    cap,side=name.split('-');cap=int(cap)
    assert len(data)==100 and list(map(sum,zip(*data)))==[30,35,32,55]
    assert max(sum(a>b for a,b,c,d in data),sum(c>d for a,b,c,d in data))<=cap
    assert sum(c<d and not a<b for a,b,c,d in data)==int(rows[cap][side+'_fixture_only_gain'])
print('All caps and eight witnesses verified')
