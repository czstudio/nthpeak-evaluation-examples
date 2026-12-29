"""Which historical fixtures are enough to distinguish a wrong lookup table?"""
from itertools import permutations,combinations
from collections import Counter
from math import factorial
import csv
def write(file,header,rows):
 with open(file+'.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def mask(order):
 return sum((x!=i)<<i for i,x in enumerate(order))
def moves():
 a=list(range(8))
 for i in range(8):
  for j in range(8):
   if i==j:continue
   b=a.copy();b.insert(j,b.pop(i));yield tuple(b)
def families():
 yield 'bijection',Counter(mask(x) for x in permutations(range(8)) if mask(x))
 yield 'one_move',Counter(map(mask,set(moves())))
 yield 'neighbors',Counter({3<<i:1 for i in range(7)})
 yield 'one_wrong',Counter({1<<i:7 for i in range(8)})
def probes(m):return ''.join(str(i) for i in range(8) if m>>i&1) or '-'
if __name__=='__main__':
 rows=[];summary=[];support=[]
 for name,hist in families():
  total=sum(hist.values());print(name,total)
  for bits,n in sorted(hist.items()):support.append([name,bits,probes(bits),n])
  for k in range(9):
   group=[]
   for subset in combinations(range(8),k):
    m=sum(1<<j for j in subset)
    left=sum(n for bits,n in hist.items() if not m&bits)
    if name=='bijection':assert left==factorial(8-k)-1
    if name=='one_wrong':assert left==7*(8-k)
    group.append([name,k,m,probes(m),total,left])
   lo=min(r[-1] for r in group);best=[r for r in group if r[-1]==lo]
   summary.append([name,k,total,lo,max(r[-1] for r in group),len(best),best[0][3]])
   rows.extend(group)
 write('panels','family size mask slots faulty undetected',rows)
 write('supports','family mask changed_slots tables',support)
 write('minimum','family size faulty min_left max_left best_panels first',summary)
