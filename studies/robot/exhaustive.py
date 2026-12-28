"""Check every donor without dropping unaffected choices. Use per-record minima."""
import numpy as np,csv,zipfile
from fractions import Fraction as F
from collections import Counter
from windows import load
with zipfile.ZipFile('windows.zip') as z:
 for t,r in enumerate(csv.DictReader(open('matched.csv')),1):
  labs,obs=load(z,t);x=np.array(obs,dtype=np.int64)
  n=len(labs);y=np.array(labs);hist=Counter()
  for i,v in enumerate(x):
   d=((x-v)**2).sum(axis=1).reshape(n,15)
   d[i//15,i%15]=2**60
   mins=d.min(axis=1)
   tied=(d==mins[:,None]).sum(axis=1)
   mat=np.broadcast_to(mins,(n,n)).copy()
   np.fill_diagonal(mat,d[:,i%15])
   votes=np.broadcast_to(tied,(n,n)).copy()
   np.fill_diagonal(votes,1)
   votes[mat!=mat.min(axis=1)[:,None]]=0
   yes=votes[:,y==y[i//15]].sum(axis=1)
   total=votes.sum(axis=1)
   hist.update((int(a),int(b)) for j,(a,b) in enumerate(zip(yes,total)) if j!=i//15)
  assert sum(hist.values())==int(r['choices'])
  assert sum(k*F(a,b) for (a,b),k in hist.items())/sum(hist.values())==F(r['swap'])
  print(t,sum(hist.values()),'matched')
