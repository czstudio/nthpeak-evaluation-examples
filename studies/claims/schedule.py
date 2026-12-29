"""Compare all nonempty sets of checkpoints. Times are one-based, wallet only."""
from replay import *
from itertools import combinations
from fractions import Fraction
keys=masks(8,4)
rows=list(csv.DictReader(open('traces.csv')))
patterns=Counter((int(a['swaps']),sum((int(a[c])!=0)<<j for j,c in enumerate('ABCDEFGH'))) for a in rows)
out=[]
for size in range(1,9):
 for visits in combinations(range(1,9),size):
  mask=sum(1<<(t-1) for t in visits)
  hits=[sum(v for (k,p),v in patterns.items() if k==r and p&mask) for r in range(1,5)]
  labels=Counter(tuple((m&((1<<t)-1)).bit_count() for t in visits) for m in keys)
  assert 4830-sum(hits)==sum(v*(v-1) for v in labels.values())
  out.append(['-'.join(map(str,visits)),size,len(labels),*hits,sum(hits)])
write('schedules','visits count signatures one two three four detected',out)
front=[]
for size in range(1,9):
 for final in [0,1]:
  candidates=[row for row in out if row[1]==size and (not final or row[0].endswith('8'))]
  best=max(x[-1] for x in candidates)
  opt=[row for row in candidates if row[-1]==best]
  front.append([size,final,len(opt),*opt[0][:1],*opt[0][2:]])
write('frontier','count require_final ties first signatures one two three four detected',front)
for row in front:print(row)
