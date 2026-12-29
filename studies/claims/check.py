"""Independent exhaustive order check using ordinary Python sets."""
import csv,itertools,math
from collections import Counter
data={(int(r['swaps']),int(r['visits'])):r for r in csv.DictReader(open('readout.csv'))}
for r in range(1,5):
 old=set('ABCD');new=set('ABCD'[r:]+'EFGH'[:r])
 ends=Counter();steps=Counter()
 for order in itertools.permutations('ABCDEFGH'):
  a,b=old.copy(),new.copy();seen=False
  for t,k in enumerate(order,1):
   a.add(k);b.add(k);diff=len(a)!=len(b);seen|=diff
   ends[t]+=diff;steps[t]+=seen
 for t in range(9):
  row=data[r,t]
  assert ends[t]*int(row['subsets'])==40320*int(row['final_hits'])
  assert steps[t]*int(row['subsets'])==40320*int(row['step_hits'])
 print(r,ends[4],steps[4],ends[8],steps[8])
# Observe all 70 possible states through the same set of visits.
states=list(map(set,itertools.combinations(range(8),4)))
for t in range(9):
 counts=[]
 for probe in itertools.combinations(range(8),t):
  signatures={tuple(x in s for x in probe) for s in states}
  counts.append(len(signatures))
 assert min(counts)==max(counts)
 print(t,min(counts))
