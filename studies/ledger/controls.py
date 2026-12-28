from audit import *
from itertools import permutations,combinations_with_replacement
import sqlite3
rows=read()
def measured(rs,mode):
 g=defaultdict(list)
 for r in rs:g[r[:3]].append(r)
 moves=errors=0
 for group in g.values():
  a=[r[-1] for r in sorted(group,key=lambda r:r[3])]
  v=sorted(a);h=len(v)//2
  b={'sort':v,'reverse':v[::-1],'maximum':v[h:]+v[:h]}[mode]
  if mode!='sort':a=v
  errors+=sum(x!=y for x,y in zip(a,b))
  moves+=sum(max(0,y-x) for x,y in zip(a,b))
 return [len(rs),sum(x[-1] for x in rs),len(g),errors,moves]
out=[]
for desc,rr in [('all',rows),('no_single_line',[r for r in rows if r[2]>1]),('drop_largest_200',sorted(rows,key=lambda r:(-r[-1],r[3]))[200:]),('UK_only',[r for r in rows if r[1]=='United Kingdom']),('outside_UK',[r for r in rows if r[1]!='United Kingdom'])]:
 for mode in ['maximum','sort','reverse']:out.append([desc,mode,*measured(rr,mode)])
write('sensitivity','sample method invoices total_pence groups wrong moved_pence',out)
# Compare the candidate files as multisets in SQLite. Each bag includes its multiplicity.
db=sqlite3.connect(':memory:')
db.execute('create table original(d,c,l,id primary key,v)')
db.execute('create table proposed(d,c,l,id primary key,v,donor unique)')
db.executemany('insert into original values(?,?,?,?,?)',rows)
with open('paired.csv') as f:
 db.executemany('insert into proposed values(?,?,?,?,?,?)',[(r['date'],r['country'],int(r['lines']),r['invoice'],int(r['new_pence']),r['donor']) for r in csv.DictReader(f)])
assert db.execute('select count(*) from proposed p join original o on (p.d,p.c,p.l,p.donor,p.v)=(o.d,o.c,o.l,o.id,o.v)').fetchone()[0]==len(rows)
def missing(a,b,cols):
 query='select '+cols+',count(*) from {} group by '+cols
 return db.execute('select count(*) from ('+query.format(a)+' except '+query.format(b)+')').fetchone()[0]
for col in ['d,c,l,id','d,c,l,v','d,c,l,id,v']:
 x,y=missing('original','proposed',col),missing('proposed','original',col)
 assert x==y==(12049 if col.endswith('id,v') else 0)
print('SQL combined keys differ in 12049 rows')
# Exhaust all ordered assignments to short multisets, including repeats.
cases=assignments=0
for n in range(1,8):
 for a in combinations_with_replacement(range(4),n):
  h=n//2
  def loss(b):return sum(x!=y for x,y in zip(a,b)),sum(max(0,y-x) for x,y in zip(a,b))
  z=loss(a[h:]+a[:h]);cases+=1
  for b in permutations(a):
   t=loss(b);assert t[0]<=z[0] and t[1]<=z[1];assignments+=1
print(cases,assignments)
