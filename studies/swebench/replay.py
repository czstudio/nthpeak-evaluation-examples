"""Python 3.10+. Pass the directory of public JSON summaries, or run fetch.py first."""
from pathlib import Path
from collections import Counter,defaultdict
from statistics import mean,median
from itertools import combinations
import json,sys,csv
root=Path(__file__).resolve().parent
raw=Path(sys.argv[1]) if len(sys.argv)>1 else root/'raw'
runs=(root/'runs.txt').read_text().splitlines()
D={r.split('v2.0.0_')[1]:json.loads((raw/(r+'.json')).read_text()) for r in runs}
issues=sorted(next(iter(D.values())))
assert len(issues)==500 and len(D)==11
assert all(sorted(t)==issues and all(type(x['resolved']) is bool for x in t.values()) for t in D.values())
repos=defaultdict(list)
for i in issues: repos[i.rsplit('-',1)[0]].append(i)
assert len(repos)==12
def score(model,ids):return mean(D[model][i]['resolved'] for i in ids)
def save(name,h,rows):
 with (root/name).open('w') as f:
  w=csv.writer(f);w.writerow(h.split());w.writerows(rows)
def rank(ids):
 return sorted(D,key=lambda k:-score(k,ids))
def macro(k,minimum=1):return mean(score(k,ids) for ids in repos.values() if len(ids)>=minimum)
rows=[]
for k in rank(issues):
 vals=list(D[k].values())
 rows.append([k,sum(x['resolved'] for x in vals),*[round(100*x,4) for x in (score(k,issues),macro(k),macro(k,20))],round(sum(x['cost'] for x in vals),4)])
print(*rows,sep='\n')
save('scores.csv','run solved issue_pct repository_pct repository_pct_min20 recorded_cost',rows)
save('by-repo.csv','repository n '+' '.join(D),[[k,len(v),*[sum(D[m][i]['resolved'] for i in v) for m in D]] for k,v in repos.items()])
print('drop one repo',Counter(rank([i for i in issues if i not in v])[0] for v in repos.values()))
print('drop django',rank([i for i in issues if i not in repos['django__django']])[:3])
def bucket(i):return sum(D[k][i]['resolved'] for k in D)
costrows=[]
for lo,hi in [(0,0),(1,5),(6,10),(11,11)]:
 ids=[i for i in issues if lo<=bucket(i)<=hi]
 vals=[D[k][i] for i in ids for k in D]
 costrows.append([lo,hi,len(ids),len(vals),sum(v['api_calls'] for v in vals),round(sum(v['cost'] for v in vals),4),round(mean(v['api_calls'] for v in vals),3),sum(v['resolved'] for v in vals)])
print(costrows)
save('workload.csv','min_solves max_solves issues runs calls recorded_cost mean_calls resolved',costrows)
print('total',sum(r[4] for r in costrows),sum(r[5] for r in costrows))
print('stratified',[(k,round(mean(v['api_calls'] for i,v in D[k].items() if bucket(i)==0),1),round(mean(v['api_calls'] for i,v in D[k].items() if bucket(i)==11),1)) for k in D])
def compare(groups):
 ids=[i for r in groups for i in repos[r]]
 micro={m:score(m,ids) for m in D}
 macro={m:mean(score(m,repos[r]) for r in groups) for m in D}
 # Use integer counts for issue totals, and treat numerical ties as ties.
 diff=lambda x,y:0 if abs(x-y)<1e-12 else 1 if x>y else -1
 changes=[(a,b) for a,b in combinations(D,2) if diff(micro[a],micro[b])*diff(macro[a],macro[b])<0]
 return len(ids),len(changes),100*(macro['minimax-2-5-high']-macro['gemini-3-flash-high']),100*(micro['minimax-2-5-high']-micro['gemini-3-flash-high'])
scenarios=[('all',list(repos)),('without seaborn',[r for r in repos if 'seaborn' not in r]),('at least 20',[r for r in repos if len(repos[r])>=20])]
sensitivity=[[label,*compare(g)] for label,g in scenarios]
print(sensitivity)
save('sensitivity.csv','scope n strict_reversals macro_gap_points micro_gap_points',sensitivity)
