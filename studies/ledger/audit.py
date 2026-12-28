"""Deterministic reassignment within nested partitions. All amounts in pence."""
import csv
from collections import Counter,defaultdict
from fractions import Fraction as F
def read():
 with open('invoices.csv') as f:
  return [(r['date'],r['country'],int(r['lines']),r['invoice'],int(r['pence'])) for r in csv.DictReader(f)]
def write(name,fields,rows):
 with open(name+'.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
def solve(rows,depth):
 groups=defaultdict(list)
 for r in rows:groups[r[:depth]].append(r)
 changed=mass=singles=0;expected=F(0);random_mass=F(0);pairs=[];profile=[]
 for k,rs in sorted(groups.items()):
  rs.sort(key=lambda r:(r[-1],r[3]));n=len(rs);h=n//2
  vals=[r[-1] for r in rs];freq=Counter(vals)
  # This rotation hits both objectives, including odd n and tied values.
  alt=rs[h:]+rs[:h];diff=[b[-1]-a[-1] for a,b in zip(rs,alt)]
  m=sum(max(x,0) for x in diff);c=sum(x!=0 for x in diff)
  assert sum(diff)==0 and m==sum(vals[n-h:])-sum(vals[:h])
  assert c==min(n,2*(n-max(freq.values())))
  changed+=c;mass+=m;singles+=int(n==1)
  expected+=n-F(sum(x*x for x in freq.values()),n)
  random_mass+=F(sum((2*j-n+1)*v for j,v in enumerate(vals)),n)
  if depth==3:
   profile.append([*k,n,c,m])
   for a,b in zip(rs,alt):pairs.append([*a,b[3],b[-1],b[-1]-a[-1]])
 if depth==3:
  write('paired','date country lines invoice pence donor new_pence delta',pairs)
  write('groups','date country lines invoices changed moved_pence',profile)
 return [depth,len(groups),singles,changed,mass,round(float(expected),3),round(float(random_mass),3)]
if __name__=='__main__':
 rows=read();assert len(set(r[3] for r in rows))==len(rows)==19960
 assert sum(r[2] for r in rows)==530100
 out=[solve(rows,i) for i in range(5)]
 write('bounds','depth groups singletons changed moved_pence mean_changed mean_moved_pence',out)
 print(sum(r[-1] for r in rows),out)
