"""Repeat the observation decision with different errors and rewards."""
from replay import *
keys=masks(8,4)
def outcomes(a,b,prizes):
 d=0;pattern=0
 for i,v in enumerate(prizes):
  d+=(((a>>i)&1)-((b>>i)&1))*v
  if d:pattern|=1<<i
 return pattern
out=[]
for name,prizes in [('equal',[7]*8),('one_bonus',[7]*7+[8]),('ascending',list(range(1,9))),('binary',[2**i for i in range(8)])]:
 for kind in ['all','adjacent','lost_one','block_exchange']:
  events=Counter()
  for a in keys:
   for b in (keys if kind!='lost_one' else masks(8,3)):
    if a==b:continue
    if kind=='adjacent' and a^b not in [3<<k for k in range(7)]:continue
    if kind=='lost_one' and a&b!=b:continue
    if kind=='block_exchange' and a^b!=255:continue
    events[outcomes(a,b,prizes)]+=1
  def hits(probes):
   m=sum(1<<(t-1) for t in probes)
   return sum(v for k,v in events.items() if m&k)
  for size in [1,2,3]:
   choices=list(combinations(range(1,9),size))
   best=max(map(hits,choices));opts=[c for c in choices if hits(c)==best]
   out.append([name,kind,size,sum(events.values()),hits([8]),hits([2,5]),best,len(opts),'-'.join(map(str,opts[0]))])
write('stress','reward errors reads pairs end at_2_5 best ties example',out)
