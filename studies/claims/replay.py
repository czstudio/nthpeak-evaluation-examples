"""A minimal save/reload experiment. Eight chests, four claims, seven coins each."""
from itertools import combinations
from collections import Counter
from math import comb
import csv,json
N=8
def masks(n,k):return [sum(1<<i for i in a) for a in combinations(range(n),k)]
def saved(m):return json.dumps({'claimed':[chr(65+i) for i in range(N) if m>>i&1],'wallet':28},sort_keys=True)
def trace(payload,actions):
 state=json.loads(payload);claims=set(state['claimed']);balance=state['wallet']
 out=[]
 for action in actions:
  if action not in claims:balance+=7;claims.add(action)
  out.append(balance)
 return out
def write(file,header,data):
 with open(file+'.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(data)
def choose(n,k):return comb(n,k) if 0<=k<=n else 0
def probabilities(n,r,t):
 # For any fixed pair with r claims lost and r introduced.
 denom=comb(n,t);a=n-2*r
 same=sum(choose(r,j)**2*choose(a,t-2*j) for j in range(r+1))
 silent=choose(a,t)
 return denom,denom-same,denom-silent
if __name__=='__main__':
 keys=masks(8,4);pairs=[];profile=Counter()
 for old in keys:
  for new in keys:
   if old==new:continue
   r=(old^new).bit_count()//2
   a,b=[trace(saved(m),'ABCDEFGH') for m in (old,new)]
   first=next(i+1 for i,(x,y) in enumerate(zip(a,b)) if x!=y)
   assert a[-1]==b[-1]==56 and first<=7
   profile[r]+=1;pairs.append([format(old,'02x'),format(new,'02x'),r,first,*[y-x for x,y in zip(a,b)]])
 write('traces','original_hex loaded_hex swaps first A B C D E F G H',pairs)
 print(profile)
 summary=[]
 for r in range(1,5):
  assert profile[r]==70*comb(4,r)**2
  for t in range(9):
   total,last,step=probabilities(8,r,t)
   summary.append([r,t,profile[r],total,last,step])
 write('readout','swaps visits pairs subsets final_hits step_hits',summary)
 print(trace(saved(15),'ABCDEFGH'),trace(saved(30),'ABCDEFGH'))
