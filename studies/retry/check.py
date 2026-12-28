"""Optional independent check using the original JSON files and SciPy."""
import csv,json,sys
from pathlib import Path
from scipy.optimize import linprog
import numpy as np
root=Path(__file__).parent
def read(name):
 with (root/name).open() as f:return list(csv.DictReader(f))
for domain in ['retail','telecom','airline']:
 models={}
 for agent,r in zip(['sonnet','gpt41','o4mini'],[x for x in read('sources.csv') if x['domain']==domain]):
  d=json.loads((Path(sys.argv[1])/r['url'].split('/')[-1]).read_bytes())
  tasks=sorted(x['id'] for x in d['tasks'])
  m=np.full((len(tasks),4),-1.)
  for row in d['simulations']:m[tasks.index(row['task_id']),row['trial']]=row['reward_info']['reward']
  assert np.all(m>=0)
  models[agent]=m
 for r in read('pairs.csv'):
  if r['domain']!=domain:continue
  x=models[r['first']][:,int(r['i'])]; y=models[r['second']][:,int(r['j'])]
  assert [int(r[k]) for k in ('first_pass','rescued','spoiled','union')]==[x.sum(),(y>x).sum(),(x>y).sum(),np.maximum(x,y).sum()]
 for r in read('bounds.csv'):
  if r['domain']!=domain:continue
  x=models[r['first']];y=models[r['switch']]
  t,f=[float(r[k])/100 for k in ['catch_pct','false_alarm_pct']]
  c=((y-x)@(np.ones((4,4))-np.eye(4))).ravel()/12
  M=np.stack([(1-x).ravel(),x.ravel()])
  assert abs(c@(M.T@[t,f])-float(r['uniform']))<1e-8
  for sign,col in [(1,'lower'),(-1,'upper')]:
   result=linprog(sign*c,A_eq=M,b_eq=M.sum(axis=1)*[t,f],bounds=(0,1),method='highs')
   assert result.success and abs(sign*result.fun-float(r[col]))<1e-8
print('396 paired rows and 180 LP endpoints checked against original simulations')
