from itertools import product
import csv,math
from collections import Counter
from pathlib import Path
def code(t):return tuple('XYZ'.index(x) for x in t)
groups={}
for r in csv.DictReader(open('triples.csv')):
    x,y,z=code(r['trace'])
    assert int(r['detected'])==int(x==z!=y)
    groups.setdefault(r['panel'],set()).add((x,y,z))
sets={frozenset((x,y,(a*x+b*y+c)%3) for x,y in product(range(3),repeat=2)) for a,b,c in product([1,2],[1,2],range(3))}
assert len(sets)==12 and sets==set(map(frozenset,groups.values()))
cnt=Counter(sum(x==z!=y for x,y,z in s) for s in sets)
assert cnt=={0:1,2:9,3:2}
for row in csv.DictReader(open('batch.csv')):
    n=int(row['draws'])
    miss=(1+9*(7/9)**n+2*(2/3)**n)/12
    distinct=math.prod((21-j)/(27-j) for j in range(n))
    for k,v in [('fixed_random_panel',1-miss),('independent_uniform',1-(7/9)**n),('distinct_uniform',1-distinct)]:
        assert abs(float(row[k])-v)<1e-11
print('Verified all affine panels and batch probabilities')
from itertools import combinations
for r in csv.DictReader(open('triples.csv')):
    t=r['trace']
    assert int(r['correct_credits'])==len(set(t))
    assert int(r['actual_credits'])==1+sum(x!=y for x,y in zip(t,t[1:]))
for group in groups.values():
    for i,j in combinations(range(3),2):
        assert len({(r[i],r[j]) for r in group})==9
for r in csv.DictReader(open('batch.csv')):
    assert r['independent_uniform']==r['resampled_panel']
