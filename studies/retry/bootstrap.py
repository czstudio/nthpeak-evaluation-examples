"""Exhaustive distribution of paired task resampling, not trial resampling."""
from collections import Counter
from pathlib import Path
import csv
root=Path(__file__).parent
rows=list(csv.DictReader((root/'patterns.csv').open()))
with (root/'bootstrap.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['domain','first','second','tasks','negative','zero','positive','observed','p025','p975','nonpositive_mass'])
 for domain in ['airline','retail','telecom']:
  for a in ('sonnet','gpt41','o4mini'):
   for b in ('sonnet','gpt41','o4mini'):
    if a==b:continue
    hist=Counter()
    for r in rows:
     if r['domain']!=domain:continue
     x,y=int(r[a]),int(r[b])
     k=sum(((y>>j)&1)-((x>>j)&1) for i in range(4) for j in range(4) if i!=j and not (x>>i)&1)
     hist[k]+=int(r['tasks'])
    N=sum(hist.values());H={0:1}
    for draw in range(N):
     new=Counter()
     for prev,c in H.items():
      for v,count in hist.items():new[prev+v]+=c*count
     H=new
    assert sum(H.values())==N**N
    def quant(m):
     acc=0
     for k in sorted(H):
      acc+=H[k]
      if 40*acc>=m*N**N:return k/12
    w.writerow([domain,a,b,N,sum(v for k,v in hist.items() if k<0),hist[0],sum(v for k,v in hist.items() if k>0),sum(k*v for k,v in hist.items())/12,quant(1),quant(39),sum(v for k,v in H.items() if k<=0)/N**N])
