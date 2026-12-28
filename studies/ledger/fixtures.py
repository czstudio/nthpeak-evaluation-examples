from audit import *
import sqlite3
from pathlib import Path
q=Path('reconcile.sql').read_text()
db=sqlite3.connect(':memory:')
for table in ['original','proposed']:
 db.execute('create table '+table+'(d text not null,c text not null,l integer not null,id text not null,v integer not null)')
a,b=[r for r in read() if r[3] in ('536530','536531')]
def check(name,source,proposal):
 for tab,rr in [('original',source),('proposed',proposal)]:
  db.execute('delete from '+tab)
  db.executemany('insert into '+tab+' values(?,?,?,?,?)',rr)
 diffs=list(db.execute(q))
 return [name,len(source)==len(proposal),sum(r[-1] for r in source)==sum(r[-1] for r in proposal),set(source)==set(proposal),len(diffs),not diffs]
def setvalue(r,n):return (*r[:-1],n)
cases=[check('order',[a,b],[b,a]),check('swap',[a,b],[setvalue(a,b[-1]),setvalue(b,a[-1])]),check('duplicate_key',[a,b],[a,setvalue(a,b[-1])]),check('multiplicity',[a,a,setvalue(b,a[-1])],[a,setvalue(b,a[-1]),setvalue(b,a[-1])])]
assert [r[-2] for r in cases]==[0,4,2,4]
write('fixtures','case count_equal total_equal set_equal discrepancy_records accepted',cases)
print(cases)
check('swap',[a,b],[setvalue(a,b[-1]),setvalue(b,a[-1])])
report=list(db.execute(Path('report.sql').read_text()))
assert report==[('536530',20175,95009,74834),('536531',95009,20175,-74834)]
write('report','invoice expected_pence delivered_pence delta_pence',report)
