from density import partition,run
from audit import *
import random
rows=read()
def subset(rr):
 cells=partition(rr)
 return [(a,b) for a,b in cells if any(b) and not all(b)]
cells=subset(rows)
largest=max(v for lists,_ in cells for vs in lists for v in vs)
def placement(seed):
 rng=random.Random(seed)
 for lists,flags in cells:
  vals=sum(lists,[])
  if seed>=0:rng.shuffle(vals)
  if largest in vals:
   j=vals.index(largest)
   for vs,uk in zip(lists,flags):
    if j<len(vs):return 'UK' if uk else 'other'
    j-=len(vs)
out=[]
for name,rr in [('all',rows),('exclude_largest',[r for r in rows if r[-1]!=largest])]:
 cc=subset(rr)
 results=[run(i,cc) for i in range(-1,200)]
 for label in (['all','UK','other'] if name=='all' else ['all']):
  keep=[r for r in results[1:] if label=='all' or placement(r[0])==label]
  for k in [1,3]:
   x=sorted(r[k+1]/r[k] for r in keep);n=len(x)
   obs=results[0][k+1]/results[0][k]
   out.append([name,label,'UK' if k==1 else 'other',n,obs,min(x),x[(n-1)//40],x[(n-1)//2],x[(39*n-1)//40],max(x),sum(t>=obs for t in x)])
print([r for r in rows if r[-1]==largest])
write('influence','sample largest_assigned_to market n observed low q025 median_lower q975 high ge_observed',out)
write('placement','seed assigned_to uk_share',[[i,placement(i),r[2]/r[1]] for i,r in enumerate(run(j,cells) for j in range(200))])
