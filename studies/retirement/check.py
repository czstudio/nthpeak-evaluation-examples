"""Independent row-level check against downloaded records, and seeded audit simulation."""
import csv,json,random,sys,statistics
from pathlib import Path
root=Path(__file__).resolve().parent
raw=Path(sys.argv[1]) if len(sys.argv)>1 else root/'raw'
data={r.split('v2.0.0_')[1]:json.loads((raw/(r+'.json')).read_text()) for r in (root/'runs.txt').read_text().splitlines()}
keys=set(next(iter(data.values())))
assert len(keys)==500 and len(data)==11 and all(set(d)==keys for d in data.values())
failed={m:{i for i in keys if not d[i]['resolved']} for m,d in data.items()}
never=set.intersection(*failed.values())
assert len(never)==59
seen=set()
with (root/'panels.csv').open() as f:
 for row in csv.DictReader(f):
  pilot=frozenset(row['pilot'].split('|'))
  assert len(pilot)==int(row['k']) and pilot not in seen and pilot<set(data)
  seen.add(pilot)
  skipped=set.intersection(*(failed[m] for m in pilot))
  withheld=[(data[m][i],i in never) for i in skipped for m in set(data)-pilot]
  assert len(skipped)==int(row['retired']) and len(skipped-never)==int(row['hidden_issues'])
  assert sum(x['resolved'] for x,_ in withheld)==int(row['hidden_successes'])
  assert sum(x['api_calls'] for x,_ in withheld)==int(row['calls_avoided'])
  assert sum(x['api_calls'] for x,h in withheld if h)==int(row['calls_on_never_solved'])
assert len(seen)==2046
print('2046 panels agree with original issue-level records')
pilot={'claude-4-5-opus-high','gemini-3-flash-high','minimax-2-5-high'}
issues=sorted(set.intersection(*(failed[m] for m in pilot)))
others=sorted(set(data)-pilot)
table=[[data[m][i]['resolved'] for m in others] for i in issues]
rng=random.Random(20261228)
with (root/'audit.csv').open() as f:
 for row in csv.DictReader(f):
  d=int(row['submissions_per_issue'])
  count=20000
  runs=[sum(any(rng.sample(line,d)) for line in rng.sample(table,40//d)) for _ in range(count)]
  any_rate=sum(x>0 for x in runs)/count
  avg=sum(runs)/count
  assert abs(any_rate-float(row['probability_any']))<.015
  assert abs(avg-float(row['expected_distinct_recoveries']))<.05
  grid=[[data[m][i]['api_calls'] for m in others] for i in issues]
  costs=[sum(sum(rng.sample(line,d)) for line in rng.sample(grid,40//d)) for _ in range(count)]
  assert abs(statistics.stdev(costs)/float(row['sd_calls'])-1)<.035
  print('simulated call SD',round(statistics.stdev(costs),2))
  print('depth',d,'simulated P(any)',any_rate,'mean recovered',avg)
