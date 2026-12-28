from windows import load,zipfile,sys,csv,F
import numpy as np
with zipfile.ZipFile(sys.argv[1]) as z,open('guard.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['task','radius','accuracy','balanced'])
 for t in range(1,6):
  labs,obs=load(z,t)
  y=np.repeat(labs,15);x=np.array(obs,dtype=np.int64);a=(x*x).sum(axis=1)
  dist=a[:,None]+a[None,:]-2*x@x.T
  for radius in (0,1,2,3,5,7,10,14):
   for i in range(len(x)):
    start=i//15*15
    dist[i,max(start,i-radius):min(start+15,i+radius+1)]=2**60
   sel=dist==dist.min(axis=1)[:,None]
   scores=[F(int(i),int(j)) for i,j in zip((sel&(y[:,None]==y[None,:])).sum(axis=1),sel.sum(axis=1))]
   bal=sum(sum(s for s,c in zip(scores,y) if c==k)/int((y==k).sum()) for k in set(labs))/len(set(labs))
   acc=sum(scores)/len(x)
   w.writerow([t,radius,acc,bal])
   if t==1:print(radius,round(float(acc)*100,3),round(float(bal)*100,3))
