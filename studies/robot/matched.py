"""Equal training size counterfactual, averaged over all possible donor records."""
import csv,sys,zipfile
import numpy as np
from fractions import Fraction as F
from collections import Counter
from windows import load
def score(dist,y,i):
 ids=np.flatnonzero(dist==dist.min())
 return F(int((y[ids]==y[i]).sum()),len(ids))
def run(t,x,labs):
 y=np.repeat(labs,15)
 n=len(labs)
 a=np.einsum('ij,ij->i',x,x)
 D=a[:,None]+a[None,:]-2*x@x.T
 np.fill_diagonal(D,2**60)
 frames=records=matched=F()
 changed=0
 for i,dist in enumerate(D):
  base=score(dist,y,i)
  frames+=base
  different=dist.copy()
  different[15*(i//15):15*(i//15+1)]=2**60
  records+=score(different,y,i)
  nearest=np.flatnonzero(dist==dist.min())
  # A donor affects the vote only if one of its 14 removed frames was a nearest tie.
  donors=set(j//15 for j in nearest if j//15!=i//15 and j%15!=i%15)
  total=(n-1-len(donors))*base
  for j in donors:
   alt=dist.copy();alt[15*j:15*j+15]=2**60
   alt[15*j+i%15]=dist[15*j+i%15]
   new=score(alt,y,i)
   changed+=int(new!=base);total+=new
  matched+=total/(n-1)
 return [t,15*(n-1),frames/len(y),matched/len(y),records/len(y),changed,len(y)*(n-1)]
with zipfile.ZipFile(sys.argv[1]) as z,open('matched.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['task','training_frames','frame','swap','record','changed','choices'])
 for t in range(1,6):
  labs,obs=load(z,t)
  row=run(t,np.array(obs,dtype=np.int64),labs)
  print([round(float(x),7) for x in row]);w.writerow(row)
