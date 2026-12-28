"""Python 3.10+. Pass the public JSON directory created by fetch.py as argv[1]."""
from pathlib import Path
import csv,sys,random,json,statistics,collections
raw=Path(sys.argv[1])
a,b=[json.loads((raw/('20260217_mini-v2.0.0_'+s+'-high.json')).read_text()) for s in ('minimax-2-5','gemini-3-flash')]
assert set(a)==set(b) and len(a)==500
groups=collections.defaultdict(list)
for k in sorted(a):groups[k.rsplit('-',1)[0]].append(int(a[k]['resolved'])-int(b[k]['resolved']))
assert len(groups)==12
print('solved',sum(v['resolved'] for v in a.values()),sum(v['resolved'] for v in b.values()))
print('both',sum(a[i]['resolved'] and b[i]['resolved'] for i in a))
other = [sum(x)/len(x) for k,x in groups.items() if 'seaborn' not in k]
print('other mean',statistics.mean(other))
print('break-even weight',-statistics.mean(other)/(1-statistics.mean(other)))
with open('paired-counts.csv','w') as f:
 w=csv.writer(f);w.writerow(['repository','n','minimax_only','gemini_only','same_verdict'])
 for k,x in groups.items():w.writerow([k,len(x),x.count(1),x.count(-1),x.count(0)])
print(collections.Counter(t for x in groups.values() for t in x))
r=random.Random(20261227)
def simulate():
 for _ in range(20000):
    sums=[sum(r.choices(x,k=len(x))) for x in groups.values()]
    macro=100*sum(s/len(x) for s,x in zip(sums,groups.values()))/12
    yield sum(sums)/5,macro,(macro*12-100)/11
for name,s in zip(['micro','macro','without_seaborn'],zip(*simulate())):
 v=sorted(s)
 print(name,'central interval (pp)',round(v[499],8),round(v[19499],8))
