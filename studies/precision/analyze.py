"""Exhaustive finite-population arithmetic, no model inference."""
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from itertools import combinations
import csv,collections
root=Path(__file__).parent
data=list(csv.DictReader((root/'values.csv').open()))
def emit(name,header,out):
 with (root/(name+'.csv')).open('w',newline='')as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(out)
def sign(x):return int(x>0)-int(x<0)
summary=[];cases=[];cross=collections.Counter();classes={}
for a,b in [('2000','2023'),('2000','2019'),('2010','2023'),('2019','2023')]:
 pool=[(r['code'],D(r[a]),D(r[b]))for r in data if r[a] and r[b]]
 for digits in range(4):
  unit=D(10)**-digits
  def rnd(x):return x.quantize(unit,rounding=ROUND_HALF_UP)
  h=collections.Counter()
  for (i,x,y),(j,u,v) in combinations(pool,2):
   d=(y-x)-(v-u)
   g=(rnd(y)-rnd(x))-(rnd(v)-rnd(u))
   l=rnd(y-x)-rnd(v-u)
   cat='source_tie' if not d else 'shown_tie' if not g else 'flip' if d*g<0 else 'same'
   safe=abs(g)>=2*unit
   assert not safe or cat=='same'
   assert l*d>=0
   h[cat]+=1;h['safe']+=safe;h['gain_ties']+=bool(d and not l)
   h['n']+=1
   if (a,b)==('2000','2023'):
    if digits in (0,1):
     if not digits:classes[i,j]=cat
     else:cross[classes[i,j],cat]+=1
    if cat=='flip':cases.append([digits,i,j,x,y,u,v,d,g,l])
  summary.append([a,b,digits,len(pool),*[h[k] for k in 'n source_tie shown_tie flip same safe gain_ties'.split()]])
emit('summary','start end digits economies pairs source_tie shown_tie flip same safe gain_ties',summary)
emit('reversals','digits A B A0 A1 B0 B1 raw_gap display_gap legend_gap',cases)
emit('transition','whole tenths pairs',[[*k,v]for k,v in sorted(cross.items())])
print(*summary[:4],sep='\n')
