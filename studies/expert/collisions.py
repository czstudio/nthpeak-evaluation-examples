"""Independent inclusion-exclusion for all 55 pairwise collisions, grouped by surviving row set."""
import csv,math,itertools
from collections import Counter
for prefix in ['', 'wide-']:
 rows=[r[4:] for r in list(csv.reader(open(prefix+'cases.csv')))[1:]]
 coefficients={(1<<len(rows))-1:1}
 for i,j in itertools.combinations(range(11),2):
    equal=sum(1<<k for k,r in enumerate(rows) if r[i]==r[j])
    new=Counter(coefficients)
    for ids,wt in coefficients.items():new[ids&equal]-=wt
    coefficients={s:m for s,m in new.items() if m}
 for row in csv.DictReader(open(prefix+'power.csv')):
    n=int(row['draw'])
    total=sum(m*math.comb(bin(s).count('1'),n) for s,m in coefficients.items())
    assert total==int(row['separate_all'])
 print(prefix or 'narrow','all pairwise counts match',len(coefficients))
