"""Independent SQL count, exhaustive pair sensitivity, source-specific checks."""
import sqlite3,csv
from collections import Counter
from itertools import combinations
from decimal import Decimal as D
from audit import read
db=sqlite3.connect(':memory:')
db.execute('create table parts(i int,series text,d int,p int,y int,f text)')
rows=read()
def units(x):
 assert x*100==int(x*100)
 return int(x*100)
db.executemany('insert into parts values(?,?,?,?,?,?)',[(r['i'],r['s'],units(r['d']),units(r['p']),units(r['w']),r['field']) for r in rows])
def sql(q):return list(db.execute(q))
for col,more in [('diameter_mode',''),('pitch_mode','and a.p=b.p'),('same_field','and a.f=b.f'),('global_mode','')]:
 query='''with votes as (select a.i,b.y,count(*) n from parts a join parts b on a.series!=b.series %s group by a.i,b.y),
 ranked as (select *,row_number() over(partition by i order by n desc,y) k from votes) select i,y from ranked where k=1'''%('' if col=='global_mode' else 'and a.d=b.d '+more)
 guesses=dict(sql(query))
 for r in csv.DictReader(open('predictions.csv')):
  assert guesses.get(int(r['id']))==(units(D(r[col])) if r[col] else None)
for cols in ['d','d,p','d,p,f']:
 print(cols,sql('with sizes as (select '+cols+',y,count(*) n from parts group by '+cols+',y), g as (select sum(n) total,max(n) biggest from sizes group by '+cols+') select count(*),sum(biggest), sum(min(total/2,total-biggest)) from g'))
with open('sensitivity.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['left','right','diameter','pitch','same_field','guess','hits'])
 for a,b in combinations(rows,2):
  if (a['d'],a['p'])!=(b['d'],b['p']) or a['w']==b['w']:continue
  y=db.execute('select y from parts where series not in (?,?) and d=? group by y order by count(*) desc,y limit 1',(a['s'],b['s'],units(a['d']))).fetchone()
  guess=D(y[0])/100 if y else None
  w.writerow([a['i'],b['i'],a['d'],a['p'],int(a['field']==b['field']),guess,int(guess in (a['w'],b['w']))])
allpairs=list(csv.DictReader(open('sensitivity.csv')))
for mask in ['thread','field']:
 pairs=[r for r in allpairs if mask=='thread' or int(r['same_field'])]
 used=set()
 for r in csv.DictReader(open('pairs.csv')):
  if r['panel']!=mask:continue
  ids={r['left_id'],r['right_id']}
  assert not ids&used
  used.update(ids)
  ref,=[x for x in pairs if {x['left'],x['right']}==ids]
  assert D(ref['guess'])==D(r['guess']) and r['hits']==ref['hits']
 print(mask,len(pairs),sum(int(r['hits']) for r in pairs),len(used))
dedup=dict(sql("""with distinct_votes as (
select distinct a.i,b.series,b.y from parts a join parts b on a.series!=b.series and a.d=b.d),
counts as (select i,y,count(*) n from distinct_votes group by i,y),
ranked as (select *,row_number() over(partition by i order by n desc,y) k from counts)
select i,y from ranked where k=1"""))
for r in csv.DictReader(open('predictions.csv')):
 x=r['series_width_vote']
 assert dedup.get(int(r['id']))==(units(D(x)) if x else None)
print('All five controls agree with SQL')
