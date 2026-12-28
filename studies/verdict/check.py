"""Cross-check with a separate grouped enumeration and direct triples."""
from pathlib import Path
import csv,itertools,collections,math
root=Path(__file__).parent
def read(f):return list(csv.DictReader((root/f).open()))
flags=read('flags.csv')
for a,b in itertools.combinations(['sonnet','gpt41','o4mini'],2):
 d=collections.defaultdict(int);start=0
 for r in flags:
  if not r['action']:continue
  sign=int(r['agent']==a)-int(r['agent']==b)
  start+=sign*int(r['outcome'])
  d[r['task']]+=sign*(int(r['action'])-int(r['outcome']))
 assert len(d)==43
 coeff={(0,start):1}
 for shift,count in collections.Counter(d.values()).items():
  new=collections.Counter()
  for i in range(count+1):
   for (n,s),f in coeff.items():new[n+i,s+i*shift]+=math.comb(count,i)*f
  coeff=new
 table=[r for r in read('migration.csv') if (r['a'],r['b'])==(a,b)]
 assert len(table)==44
 for k,r in enumerate(table):
  v={s:w for (n,s),w in coeff.items() if n==k}
  assert [min(v),max(v),sum(w for s,w in v.items() if s>0),v.get(0,0),sum(v.values())]==[int(r[c]) for c in ['minimum','maximum','ahead','tied','subsets']]
  if k in [1,2,3,4]:
   assert collections.Counter(start+sum(g) for g in itertools.combinations(d.values(),k))==v
 assert sum(coeff.values())==2**43
print('All three pairs, 132 rows, all subsets through size four checked')
