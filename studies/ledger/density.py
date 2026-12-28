"""Keep each day × line-count × country cell size. Shuffle only the amounts."""
from audit import *
import random
def partition(data):
 cells=defaultdict(lambda:defaultdict(list))
 for d,c,l,i,v in data:cells[d,l][c].append(v)
 return [(list(g.values()),[k=='United Kingdom' for k in g]) for g in cells.values()]
def run(seed,cells):
 rng=random.Random(seed)
 totals=[0,0,0,0]
 for lists,flags in cells:
  if not any(flags) or all(flags):continue
  vals=[x for a in lists for x in a]
  if seed>=0:rng.shuffle(vals)
  start=0
  for a,uk in zip(lists,flags):
   n=len(a);v=sorted(vals[start:start+n]);start+=n
   h=n//2;k=0 if uk else 2
   totals[k]+=sum(v);totals[k+1]+=sum(v[n-h:])-sum(v[:h])
 return [seed,*totals]
cells=partition(read())
out=[run(i,cells) for i in range(-1,200)]
write('overlap','seed uk_total uk_moved other_total other_moved',out)
for k in [1,3]:
 r=sorted(row[k+1]/row[k] for row in out[1:])
 print(out[0][k+1]/out[0][k],r[4],r[99],r[194])
print(out[0])
