"""Exploratory robustness. Ten new mask banks, same data split, panels and writer test."""
import csv,random,sys,zipfile,numpy as np
from statistics import mean
import analyze as a
with zipfile.ZipFile(sys.argv[1])as z:
 train,test=[np.loadtxt(z.open('optdigits.'+name),delimiter=',',dtype=np.int32) for name in ('tra','tes')]
with (a.root/'split.csv').open()as f:parts={r['part']:list(map(int,r['zero_based_rows'].split()))for r in csv.DictReader(f)}
ref=train[parts['train']];evaluation=np.vstack((train[parts['panel']],train[parts['check']],test))
rng=random.Random(20261229);panels=[rng.sample(range(500),500)for _ in range(200)]
out=[]
for seed in range(701,711):
 rng=random.Random(seed)
 masks=[sorted(rng.sample(range(64),20))for _ in range(100)]
 assert len(set(map(tuple,masks)))==100
 flags=[]
 for mask in masks:
  x=np.ascontiguousarray(ref[:,mask],dtype=np.float32)
  y=np.ascontiguousarray(evaluation[:,mask],dtype=np.float32)
  score=y@x.T
  score*=-2;score+=np.sum(x*x,axis=1)
  flags.append(ref[score.argmin(axis=1),64]==evaluation[:,64])
 flags=np.array(flags)
 a.H=flags[:,500:823].sum(axis=1).tolist();a.W=flags[:,823:].sum(axis=1).tolist()
 for k,m in [(20,100),(100,20),(500,4)]:
  values=[a.detail(a.group(flags[:,p[:k]].sum(axis=1).tolist()),m,k) for p in panels[:1 if k==500 else 200]]
  out.append([seed,k,m,*map(mean,zip(*values))])
 print(seed,[round(r[5],5)for r in out[-3:]],flush=True)
a.emit('pools','seed size candidates validation check writers perfect top_count tied',out)
