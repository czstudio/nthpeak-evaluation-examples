from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import csv,zipfile,sys

def load(z,t):
 a=[x.strip() for x in z.read(f'lp{t}.data').decode().splitlines() if x.strip()]
 assert len(a)%16==0
 labels=a[::16]
 obs=[tuple(map(int,line.split())) for i,line in enumerate(a) if i%16]
 assert all(len(x)==6 for x in obs) and len(obs)==15*len(labels)
 return labels,obs

def nearest(obs,i):
 x=obs[i]; event=i//15
 best=[float('inf')]*2
 nodes=[[],[]]
 for j,y in enumerate(obs):
  if j==i:continue
  k=int(event!=j//15)
  a,b,c,d,e,f=x[0]-y[0],x[1]-y[1],x[2]-y[2],x[3]-y[3],x[4]-y[4],x[5]-y[5]
  dist=a*a+b*b+c*c+d*d+e*e+f*f
  if dist<best[k]:best[k]=dist;nodes[k]=[j]
  elif dist==best[k]:nodes[k].append(j)
 return best,nodes

def run(archive):
 with zipfile.ZipFile(archive) as z,open('neighbors.csv','w',newline='') as f,open('summary.csv','w',newline='') as g:
  w=csv.writer(f,lineterminator='\n');v=csv.writer(g,lineterminator='\n')
  w.writerow(['task','record','frame','label','within_d2','between_d2','within_ties','between_ties','between_hits','same_weight','frame_accuracy','record_accuracy'])
  v.writerow(['task','records','frames','same_weight','frame_accuracy','record_accuracy','shuffle_frame','shuffle_record','gain','pure_copy','tie','other'])
  for t in range(1,6):
   labels,obs=load(z,t);n=len(labels);N=len(obs)
   q=F(sum(c*(c-1) for c in Counter(labels).values()),n*(n-1))
   B=A=C=F();counts=Counter()
   for i in range(N):
    (ds,do),(a,b)=nearest(obs,i)
    hits=sum(labels[j//15]==labels[i//15] for j in b)
    c=F(hits,len(b))
    h=F(1) if ds<do else F(0) if ds>do else F(len(a),len(a)+len(b))
    score=h+(1-h)*c
    B+=h;A+=score;C+=c
    counts[(ds>do)-(ds<do)]+=1
    w.writerow([t,i//15+1,i%15+1,labels[i//15],ds,do,len(a),len(b),hits,h,score,c])
   row=[t,n,N,B/N,A/N,C/N,q+(1-q)*B/N,q,(A-C)/N,counts[-1],counts[0],counts[1]]
   v.writerow(row);print([round(float(x),6) for x in row],flush=True)
if __name__=='__main__':run(sys.argv[1] if len(sys.argv)>1 else 'windows.zip')
