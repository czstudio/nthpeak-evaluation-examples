"""Aggregate the pinned public run summaries. Point at the directory created by ../retirement/fetch.py."""
from pathlib import Path
import sys,json,csv,itertools,collections
here=Path(__file__).resolve().parent
runs=(here/'../retirement/runs.txt').read_text().splitlines()
raw=Path(sys.argv[1])
data={run.split('v2.0.0_')[1]:json.loads((raw/(run+'.json')).read_text()) for run in runs}
base=list(csv.DictReader((here/'../swebench/by-repo.csv').open()))
assert len(data)==11 and len(base)==12
issues=sorted(next(iter(data.values())))
assert len(issues)==500
groups={r['repository']:[k for k in issues if k.rsplit('-',1)[0]==r['repository']] for r in base}
assert sum(map(len,groups.values()))==500
for name,v in data.items():
 assert sorted(v)==issues and all(type(x['resolved']) is bool for x in v.values())
 for r in base:
  ids=groups[r['repository']]
  assert len(ids)==int(r['n']) and sum(v[i]['resolved'] for i in ids)==int(r[name])
with (here/'counts.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('screen buyer repository neither buyer_only screen_only both'.split())
 for a,b in itertools.permutations(data,2):
  for repo,ids in groups.items():
   c=collections.Counter(2*data[a][k]['resolved']+data[b][k]['resolved'] for k in ids)
   w.writerow([a,b,repo,*[c[i] for i in range(4)]])
