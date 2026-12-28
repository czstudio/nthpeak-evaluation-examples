"""Independent integer check. Also generate a display-only question set and separate answer key."""
import csv,itertools,collections
from pathlib import Path
root=Path(__file__).parent
def read(n):
 with (root/(n+'.csv')).open() as f:return list(csv.DictReader(f))
def emit(n,fields,rs):
 with (root/(n+'.csv')).open('w',newline='')as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(fields.split());w.writerows(rs)
values=read('values')
assert len(values)==len({r['code'] for r in values})==217
k=max(len(v.partition('.')[2]) for r in values for a,v in r.items() if a!='code')
def integer(v):
 a,_,b=v.partition('.')
 return int(a+b.ljust(k,'0'))
tab={r['code']:[integer(r[y])for y in ['2000','2023']]for r in values}
def nearest(x,u,even=False):
 q,r=divmod(abs(x),u)
 return (-1 if x<0 else 1)*(q+int(2*r>u or (2*r==u and (not even or q%2))))
def s(x):return (x>0)-(x<0)
def fmt(x):return str(x//10)+'.'+str(x%10)
audit=[];questions=[];key=[]
for d in range(4):
 unit=10**(k-d);h=collections.Counter()
 for n,(a,b) in enumerate(itertools.combinations(sorted(tab),2),1):
  x,y=tab[a];z,w=tab[b];first=y-x;second=w-z;gap=first-second
  p,q,r,t=[nearest(i,unit) for i in (x,y,z,w)]
  shown=q-p-t+r
  direct=nearest(first,unit)-nearest(second,unit)
  even=sum(nearest(i,unit,True)*j for i,j in zip((x,y,z,w),(-1,1,1,-1)))
  assert abs(shown*unit-gap)<2*unit
  h['flips']+=shown*gap<0;h['even_flips']+=even*gap<0
  h['opposed']+=shown*direct<0;h['display_only']+=bool(shown and not direct)
  h['legend_only']+=bool(direct and not shown)
  h['both_tie']+=not (direct or shown)
  h['safe']+=abs(shown)>=2
  h['one_step']+=abs(shown)==1
  h['raw_equal_display_unequal']+=bool(shown and not gap)
  if d==1:
   questions.append([n,*map(fmt,(p,q,r,t))])
   key.append([n,a,b,*[('tie','A','B')[s(i)] for i in (shown,direct,gap)],int(abs(shown)>=2)])
 ref=read('summary')[d]
 assert h['flips']==int(ref['flip']) and h['safe']==int(ref['safe'])
 cols='flips even_flips opposed display_only legend_only both_tie safe one_step raw_equal_display_unequal'
 audit.append([d,*[h[i] for i in cols.split()]])
emit('audit','digits '+cols,audit)
emit('questions','id A0 A1 B0 B1',questions)
emit('key','id code_A code_B from_display from_rounded_gains from_source certified',key)
print(audit)
