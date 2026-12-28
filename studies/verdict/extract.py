"""Read pinned historical airline logs, retaining no messages or tool arguments."""
from pathlib import Path
import csv,json,sys,subprocess
root=Path(__file__).resolve().parent
cache=Path(sys.argv[1]);cache.mkdir(parents=True,exist_ok=True)
rows=[];sources=list(csv.DictReader((root.parent/'retry/sources.csv').open()))
for agent,source in zip(['sonnet','gpt41','o4mini'],[x for x in sources if x['domain']=='airline'],strict=True):
 url=source['url'];path=cache/url.split('/')[-1]
 if not path.exists():subprocess.run(['curl','-fsSL','--retry','1',url,'-o',str(path)],check=True)
 d=json.loads(path.read_bytes())
 assert d['info']['agent_info']['llm']==source['agent']
 tasks={r['id']:r for r in d['tasks']}
 if rows:assert tasks==previous
 previous=tasks
 assert len(tasks)==50 and len(d['simulations'])==200
 for r in d['simulations']:
  task=r['task_id'];ref=tasks[task]['evaluation_criteria']['actions']
  names=[x['name'] for x in ref]
  a=r['reward_info'];checks=a['action_checks'] or []
  assert a['reward_basis']==['DB','COMMUNICATE']
  parts=a['reward_breakdown']
  assert a['reward']==parts['DB']*parts['COMMUNICATE']
  assert all(x in [0,1] for x in [a['reward'],*parts.values()])
  assert len(ref)==len(checks) and sorted(names)==sorted(x['action']['name'] for x in checks)
  assert all(isinstance(x['action_match'],bool) for x in checks)
  tools=[t['name'] for m in r['messages'] for t in (m.get('tool_calls') or [])]
  kind='empty' if not names else ('lookup' if set(names)<={'get_user_details','get_reservation_details'} else 'other')
  rows.append([int(task),agent,r['trial'],kind,len(ref),int(parts['DB']),int(parts['COMMUNICATE']),int(a['reward']),int(all(x['action_match'] for x in checks)) if checks else '',int('cancel_reservation' in tools),int('transfer_to_human_agents' in tools)])
assert len({tuple(x[:3]) for x in rows})==600
with (root/'flags.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('task agent trial kind checks db communicate outcome action cancel_call transfer_call'.split());w.writerows(sorted(rows))
