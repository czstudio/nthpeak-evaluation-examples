from windows import load,zipfile,csv,F,sys,Counter
import numpy as np
def trial(obs,labs,metric):
 x=np.array(obs,dtype=np.int64);n=len(labs)
 y=np.repeat(labs,15)
 if metric=='force':x=x[:,:3]
 if metric=='torque':x=x[:,3:]
 if metric=='l1':
  d=sum(abs(col[:,None]-col[None,:]) for col in x.T)
 else:
  a=(x*x).sum(axis=1)
  d=a[:,None]+a[None,:]-2*x@x.T
 np.fill_diagonal(d,2**60)
 if metric=='no_exact':d[d==0]=2**60
 def scores():
  assert d.min(axis=1).max()<2**60
  near=d==d.min(axis=1)[:,None]
  return sum(F(int(a),int(b)) for a,b in zip((near&(y[:,None]==y[None,:])).sum(axis=1),near.sum(axis=1)))/len(x)
 f=scores()
 for j in range(n):d[15*j:15*j+15,15*j:15*j+15]=2**60
 r=scores()
 for j in range(n):
  for k in range(j):
   if obs[15*j:15*j+15]==obs[15*k:15*k+15]:
    d[15*j:15*j+15,15*k:15*k+15]=2**60
    d[15*k:15*k+15,15*j:15*j+15]=2**60
 g=scores()
 return f,r,g
with zipfile.ZipFile(sys.argv[1]) as z,open('stress.csv','w',newline='') as out:
 w=csv.writer(out,lineterminator='\n');w.writerow(['task','metric','frame','record','vector'])
 for t in range(1,6):
  labs,obs=load(z,t)
  for m in ('raw','l1','force','torque','no_exact'):
   a,b,c=trial(obs,labs,m);w.writerow([t,m,a,b,c])
   print(t,m,*[round(float(s)*100,3) for s in [a,b,c,a-b]])
