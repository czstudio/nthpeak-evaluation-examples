"""Optional regeneration of anonymous outcome histograms from the paper archive."""
from pathlib import Path
import csv,sys,json,subprocess
from collections import Counter
root=Path(__file__).resolve().parent
cache=Path(sys.argv[1])
cache.mkdir(exist_ok=True,parents=True)
agents=['claude-3-7-sonnet-20250219','gpt-4.1-2025-04-14','o4-mini-2025-04-16']
base='https://raw.githubusercontent.com/sierra-research/tau2-bench/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final/'
rows=[];sources=[]
for domain,N in [('airline',50),('retail',114),('telecom',114)]:
 blocks=[]
 for agent in agents:
  name=f'{agent}_{domain}_default_{agents[1]}_4trials.json'
  path=cache/name
  if not path.exists():
   subprocess.run(['curl','-fsSL','--retry','1',base+name,'-o',str(path)],check=True)
  d=json.loads(path.read_bytes());info=d['info']
  assert info['agent_info']['llm']==agent and info['user_info']['llm']==agents[1]
  tasks={r['id']:r for r in d['tasks']}
  if blocks:assert tasks==previous
  previous=tasks
  trials={}
  for r in d['simulations']:
   k=r['task_id'],r['trial']
   assert k not in trials and r['seed']==[626729,373753,361454,1567][k[1]]
   y=r['reward_info']['reward'];assert y in (0,1)
   trials[k]=int(y)
  assert len(tasks)==len(d['tasks'])==N and len(trials)==4*N
  blocks.append({t:sum(trials[t,j]<<j for j in range(4)) for t in tasks})
  sources.append([domain,agent,base+name,N,sum(trials.values())])
 for bits,n in sorted(Counter(tuple(b[t] for b in blocks) for t in tasks).items()):
  rows.append([domain,*bits,n])
for file,header,data in [('patterns.csv',['domain','sonnet','gpt41','o4mini','tasks'],rows),('sources.csv',['domain','agent','url','tasks','passes'],sources)]:
 with (root/file).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header);w.writerows(data)
