"""Separate direct enumeration and rank checks for single-stage subset expectations."""
from analyze import P,H,W,group,detail,emit,root
import random,csv,statistics,itertools,math
def validate():
 rng=random.Random(20261229);results=[];lot=[];summary=[]
 for t in range(200):
  order=rng.sample(range(500),500)
  v=[sum(p[i]for i in order[:20]) for p in P]
  best=max(v);ids=[i for i,x in enumerate(v)if x==best]
  lot.append([t,best,len(ids),W[min(ids)],W[max(ids)],statistics.mean(W[i]for i in ids),int(64 in ids),int(64 in ids)/len(ids)])
  if t==0:
   for i in ids:print(i,H[i],W[i])
   for m in (1,2,3):
    a=detail(group(v),m,20)
    n=0;tot=[0.]*6
    for sample in itertools.combinations(range(100),m):
     top=max(v[i]for i in sample);s=[i for i in sample if v[i]==top]
     row=[top/20,sum(H[i] for i in s)/len(s)/323,sum(W[i] for i in s)/len(s)/1797,top==20,len(s),len(s)>1]
     for j,x in enumerate(row):tot[j]+=x
     n+=1
    assert max(abs(x/n-y)for x,y in zip(tot,a))<1e-10
    print('direct',m,n)
  for k in [20,100,500]:
   if k==500 and t>0:continue
   scores=[sum(p[i]for i in order[:k]) for p in P]
   for m in [1,4,10,20,50,100]:
    # Random tie order implies the mean outcome in each tied block at each occupied rank.
    seq=sorted(range(100),key=scores.__getitem__)
    bins={}
    for i in seq:bins.setdefault(scores[i],[]).append(i)
    prob=[math.comb(j,m-1)/math.comb(100,m) for j in range(100)]
    truth=sum(p*statistics.mean(W[h] for h in bins[scores[i]])for p,i in zip(prob,seq))/1797
    assert abs(truth-detail(group(scores),m,k)[2])<1e-12
    results.append([k,m,t,truth])
 emit('lottery','draw best ties first_hits last_hits mean_hits includes_mask_id_64 chance_mask_id_64',lot)
 print('lottery',*[statistics.mean(r[i] for r in lot) for i in range(3,8)])
 curves=list(csv.DictReader((root/'curve.csv').open()))
 for k,m in sorted(set((r[0],r[1])for r in results)):
  truth=statistics.mean(x[3]for x in results if x[:2]==[k,m])
  x=next(y for y in curves if (int(y['size']),int(y['candidates']))==(k,m))
  assert abs(float(x['writers'])-truth)<1e-12
  summary.append([k,m,truth])
 emit('rankcheck','size candidates test',summary)
if __name__=='__main__':validate()
