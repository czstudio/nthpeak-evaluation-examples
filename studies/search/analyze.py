"""Average over subsets exactly given a panel. Panel draws themselves are Monte Carlo."""
import csv,random,collections,statistics
from math import comb
from pathlib import Path
root=Path(__file__).parent
def emit(file,header,rows):
 with (root/(file+'.csv')).open('w',newline='')as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
R=list(csv.DictReader((root/'runs.csv').open()))
assert len(R)==101
assert all([len(r[k])for k in ['panel','check','writers']]==[500,323,1797]for r in R)
P=[list(map(int,r['panel']))for r in R[:100]]
H=[r['check'].count('1') for r in R];W=[r['writers'].count('1') for r in R]
def group(v):
 buckets=collections.defaultdict(list)
 for i,x in enumerate(v):buckets[x].append(i)
 low=0;result=[]
 for x,ids in sorted(buckets.items()):
  b=len(ids)
  result.append((x,low,b,sum(H[i] for i in ids)/b,sum(W[i] for i in ids)/b))
  low+=b
 return result
def detail(groups,m,k):
 den=comb(100,m);valid=check=writers=perfect=ties=joint=0
 for x,L,b,h,w in groups:
  count=comb(L+b,m)-comb(L,m)
  if not count:continue
  valid+=count*x;check+=count*h;writers+=count*w
  if x==k:perfect+=count
  ties+=b*comb(L+b-1,m-1)
  joint+=count-b*comb(L,m-1)
 return (valid/den/k,check/den/323,writers/den/1797,perfect/den,ties/den,joint/den)
def run():
 rng=random.Random(20261229)
 order=[rng.sample(range(500),500) for _ in range(200)]
 summary=[];panel=[];examples=[];out={}
 for k in [20,100,500]:
  sets=[]
  for t,p in enumerate(order[:1 if k==500 else 200]):
   v=[sum(row[i]for i in p[:k]) for row in P]
   groups=group(v);sets.append(groups)
   ids=[i for i,x in enumerate(v)if x==max(v)]
   examples.append([k,t,max(v),len(ids),min(W[i]for i in ids),max(W[i]for i in ids),' '.join(map(str,ids))])
  for m in range(1,101):
   scores=[detail(g,m,k)for g in sets]
   a=[statistics.mean(s)for s in zip(*scores)]
   summary.append([k,m,len(sets),*a]);out[k,m]=scores
   if (k,m) in [(20,100),(100,20),(500,4)]:
    for t,v in enumerate(scores):panel.append([k,m,t,*v])
   if m in [1,4,20,50,100]:print(k,m,*[round(x,6)for x in a])
 cols=' validation check writers perfect top_count tied'
 emit('curve','size candidates panels'+cols,summary);emit('budget','size candidates draw'+cols,panel)
 emit('winners','size draw hits tied min_test_hits max_test_hits ids',examples)
 emit('masks','id panel check writers',[[i,r['panel'].count('1'),H[i],W[i]]for i,r in enumerate(R)])
 print('baseline',H[-1],W[-1],'max',max(W[:-1]),'panel comparisons',sum(x[2]>y[2]for x,y in zip(out[100,20],out[20,100])))
if __name__=='__main__':run()
