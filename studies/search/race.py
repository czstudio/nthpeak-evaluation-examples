"""Equal validation costs, fixed pool. Monte Carlo for tied finalists at two stages."""
from analyze import P,W,H,group,detail,emit
from statistics import mean
import random
def run():
 rng=random.Random(20261229);lot=random.Random(2381)
 by={};rows=[];staged=[]
 sizes=[k for k in range(20,501)if 2000%k==0]
 for t in range(200):
  order=rng.sample(range(500),500)
  sums=[[0]*100]
  for j in order:sums.append([x+p[j] for x,p in zip(sums[-1],P)])
  for k in sizes:
   m=2000//k
   v=detail(group(sums[k]),m,k)
   by.setdefault((k,m),[]).append(v)
  for first,keep,extra in [(10,10,100),(5,15,100),(15,5,100),(10,20,50),(10,5,200)]:
   a=sums[first]
   cut=sorted(a,reverse=True)[keep-1]
   top=[i for i,x in enumerate(a) if x>cut];ties=[i for i,x in enumerate(a) if x==cut]
   assert 100*first+keep*extra==2000
   fresh=[v-u for u,v in zip(a,sums[first+extra])]
   results=[]
   for _ in range(100):
    ids=top+lot.sample(ties,keep-len(top))
    best=max(fresh[i] for i in ids);w=[i for i in ids if fresh[i]==best]
    results.append((best/extra,mean(H[i]for i in w)/323,mean(W[i] for i in w)/1797,int(64 in ids),int(64 in w)/len(w)))
   staged.append([first,keep,extra,t,*map(mean,zip(*results))])
 for (k,m),vals in by.items():
  rows.append([k,m,*map(mean,zip(*vals))])
 emit('grid','size candidates validation check writers perfect top_count tied',rows)
 emit('stages','first keep extra draw second check writers retained_mask_id_64 selected_mask_id_64',staged)
 agg=[]
 for param in sorted(set(tuple(x[:3])for x in staged)):
  sub=[x for x in staged if tuple(x[:3])==param]
  beats=sum(x[6]>y[2]for x,y in zip(sub,by[100,20]))
  agg.append([*param,*map(mean,zip(*(r[4:] for r in sub))),beats])
 emit('race','first keep extra second check writers retained_mask_id_64 selected_mask_id_64 beats_20x100',agg)
if __name__=='__main__':run()
