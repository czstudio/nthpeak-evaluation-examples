"""Sharp range for a randomized first-answer gate at fixed aggregate rates."""
import csv
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
root=Path(__file__).parent
rows=list(csv.DictReader((root/'patterns.csv').open()))
def extreme(hist,p,reverse):
 budget=sum(hist.values())*p
 result=0
 for x in sorted(hist,reverse=reverse):
  n=min(budget,hist[x]);result+=n*x;budget-=n
 assert budget==0
 return result
with (root/'bounds.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('domain first switch catch_pct false_alarm_pct lower uniform upper'.split())
 with (root/'contrasts.csv').open('w',newline='') as g:
  v=csv.writer(g,lineterminator='\n');v.writerow('domain first switch primary_pass contrast slots'.split())
  for d in ('retail','telecom','airline'):
   for a in ('sonnet','gpt41','o4mini'):
    for b in ('sonnet','gpt41','o4mini'):
     if b==a:continue
     hist=[Counter(),Counter()]
     for r in rows:
      if r['domain']!=d:continue
      for i in range(4):
       x,y=int(r[a]),int(r[b])
       diff=(y&~(1<<i)).bit_count()-(x&~(1<<i)).bit_count()
       hist[(x>>i)&1][diff]+=int(r['tasks'])
     for flag,h in enumerate(hist):
      for k,n in sorted(h.items()):v.writerow([d,a,b,flag,k,n])
     for t,u in [(100,0),(80,10),(80,20),(100,100),(0,0)]:
      q=(F(t,100),F(u,100))
      lo,hi=[sum(extreme(h,p,reverse) for h,p in zip(hist,q))/12 for reverse in [False,True]]
      mid=sum(sum(x*n for x,n in h.items())*p for h,p in zip(hist,q))/12
      assert lo<=mid<=hi
      w.writerow([d,a,b,t,u,float(lo),float(mid),float(hi)])
