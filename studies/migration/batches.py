from sweep import *
from pathlib import Path
import json,subprocess,sys
base='ABCDEFGH'
tables=[('move',''.join(base[i] for i in p)) for p in sorted(set(moves()))]
tables+=[('insert',base[:i]+'X'+base[i:]) for i in range(9)]
tables+=[('swap13','ADCBEFGH'),('identity',base)]
panels=[row['slots'] for row in csv.DictReader(open('panels.csv')) if row['family']=='one_move' and row['size']=='4' and row['undetected']=='0']
assert len(panels)==5
out=[]
for slots in panels+['0123','7','01234567']:
 jobs=[(table,dict(schema=1,slot=int(i),lives=3)) for _,table in tables for i in slots]
 result=json.loads(subprocess.check_output([sys.executable,'-B','runner.py'],input=json.dumps(jobs),text=True))
 assert len(result)==len(jobs)
 for j,(k,table) in enumerate(tables):
  a=result[j*len(slots):(j+1)*len(slots)]
  assert all(x==y and x['schema']==2 and x['lives']==3 for x,y in a)
  expected=''.join(base[int(i)] for i in slots)
  actual=''.join(x['checkpoint'] for x,y in a)
  assert actual==''.join(table[int(i)] for i in slots)
  out.append([slots,k,table,expected,actual,int(expected!=actual)])
 print(slots,Counter(r[1] for r in out if r[0]==slots and r[-1]))
write('batches','slots family table expected observed detected',out)
for panel in panels:
 assert sum(r[-1] for r in out if r[0]==panel and r[1]=='move')==49
for panel,kind,expected in [('7','insert',8),('7','move',13),('0123','move',40),('0246','swap13',0),('01234567','swap13',1)]:
 assert sum(r[-1] for r in out if r[0]==panel and r[1]==kind)==expected
assert all(not r[-1] for r in out if r[1]=='identity')
