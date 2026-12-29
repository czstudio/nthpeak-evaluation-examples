"""Check the weighted draw recursion by inverting subset counts."""
from itertools import combinations
from collections import Counter
import csv
from fractions import Fraction as F
data=list(csv.DictReader(open('sampling.csv')))
panels=list(csv.DictReader(open('panels.csv')))
for k,w in [('uniform',[1]*8),('front_loaded',[16,8,4,2,1,1,1,1]),('absent_tail',[1]*6+[0,0])]:
 weights=[sum(x for i,x in enumerate(w) if 1<<i&m) for m in range(256)]
 for t in sorted(set(int(r['draws']) for r in data)):
  ways=[v**t for v in weights]
  for i in range(8):
   for mask in range(256):
    if mask&(1<<i):ways[mask]-=ways[mask^(1<<i)]
  assert min(ways)>=0 and sum(ways)==sum(w)**t
  for row in data:
   if row['distribution']!=k or int(row['draws'])!=t:continue
   n=sum(ways[int(r['mask'])] for r in panels if r['family']==row['family'] and r['undetected']=='0')
   assert f'{float(F(n,sum(w)**t)):.10f}'==row['coverage']
print(len(data),'probabilities reproduced independently')
