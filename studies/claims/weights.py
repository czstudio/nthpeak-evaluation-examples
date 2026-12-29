"""Maximize expected detection along the path from one swap to four swaps."""
from replay import *
from fractions import Fraction as F
data=[r for r in csv.DictReader(open('schedules.csv')) if r['count']=='2']
out=[]
for low,high in combinations('one two three four'.split(),2):
 scores={}
 for r in data:
  counts=dict(one=1120,two=2520,three=1120,four=70)
  a=F(int(r[low]),counts[low]);b=F(int(r[high]),counts[high])
  scores[r['visits']]=a,b
 points={F(0),F(1)}
 for (a,b),(c,d) in combinations(scores.values(),2):
  if a-b!=c-d:
   p=(a-c)/(a-b-c+d)
   if 0<p<1:points.add(p)
 def winners(x):
  s={k:a*(1-x)+b*x for k,(a,b) in scores.items()}
  return ' '.join(k for k,v in s.items() if v==max(s.values()))
 x=sorted(points)
 for l,h in zip(x,x[1:]):
  best=winners((l+h)/2)
  if out and out[-1][:2]==[low,high] and out[-1][4]==best:out[-1][3]=h
  else:out.append([low,high,l,h,best])
write('weighting','first second lower_weight_second upper_weight_second best_interior',out)
print(out)
