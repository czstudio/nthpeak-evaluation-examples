"""Upper envelope of all two-reading policies, uniform given each fault family."""
from replay import *
from fractions import Fraction as F
rows=[x for x in csv.DictReader(open('schedules.csv')) if int(x['count'])==2]
policies={}
for row in rows:
 s=row['visits'];i,j=map(int,s.split('-'))
 a=F(int(row['detected']),4830)
 b=F(sum(bool(m&(1<<p)) for m in masks(8,4) for p in range(j)),280)
 assert b==F(j,8)
 policies.setdefault((a,b),[]).append(s)
def best(p):return max(policies,key=lambda ab:(1-p)*ab[0]+p*ab[1])
points={F(0),F(1)}
for (a,b),(c,d) in combinations(policies,2):
 if a-b!=c-d:
  p=(a-c)/(a-b-c+d)
  if 0<p<1:points.add(p)
x=sorted(points);out=[]
for lo,hi in zip(x,x[1:]):
 a,b=best((lo+hi)/2)
 names=' '.join(policies[a,b])
 if out and out[-1][2]==names:out[-1][1]=hi
 else:out.append([lo,hi,names,int(a*4830),int(b*280)])
write('mixture','lower upper policies substitutions deletions',out)
print(out)
