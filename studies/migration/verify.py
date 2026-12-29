"""Independent lookup check using literal dictionary outputs, plus paired archive tests."""
import csv,json
from itertools import permutations,combinations
from collections import Counter
import control,patched
from sweep import write
original=tuple('ABCDEFGH')
def move(i,j):
 a=list(original);v=a[i];del a[i];return tuple(a[:j]+[v]+a[j:])
tables={'neighbors':{move(i,i+1) for i in range(7)},
'one_move':{move(i,j) for i in range(8) for j in range(8) if i!=j},
'one_wrong':{original[:i]+(original[j],)+original[i+1:] for i in range(8) for j in range(8) if i!=j}}
for row in csv.DictReader(open('panels.csv')):
 probes=[i for i in range(8) if int(row['mask'])&(1<<i)]
 if row['family']=='bijection':
  unobserved=[original[i] for i in range(8) if i not in probes]
  left=sum(1 for p in permutations(unobserved) if list(p)!=unobserved)
 else:left=sum(all(t[i]==original[i] for i in probes) for t in tables[row['family']])
 assert left==int(row['undetected'])
logs=[]
for name,loader in [('control',control),('patched',patched)]:
 for source,answer in [(dict(schema=1,slot=i,lives=3),x) for i,x in enumerate(['harbor','quarry'])]+[(dict(schema=2,checkpoint=x,lives=3),x) for x in ('harbor','market','quarry')]:
  first=loader.convert(source);second=loader.convert(json.loads(json.dumps(first)))
  assert first==second and first['lives']==3
  ok=first['checkpoint']==answer
  assert ok or (name=='control' and source.get('slot')==1)
  logs.append([name,source['schema'],source.get('slot',answer),answer,first['checkpoint'],second['checkpoint'],int(ok)])
write('loaders','reader schema input expected first second correct',logs)
print('All 1,024 panel counts and 10 loader controls checked')
