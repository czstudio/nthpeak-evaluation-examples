"""Independent set-based playback and worst shortfall over 16 scenarios."""
from replay import write
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
import csv
ids=set(range(8));states=list(map(set,combinations(range(8),4)))
def walk(claimed,pay):
 total=28
 for i,p in enumerate(pay):
  if i not in claimed:total+=p
  yield total
allsets=list(map(frozenset,[s for k in range(1,9) for s in combinations(range(8),k)]))
scores={}
for rule,pay in [('equal',[7]*8),('one_bonus',[7]*7+[8]),('ascending',list(range(1,9))),('binary',[1<<i for i in range(8)])]:
 for name in ['all','adjacent','lost_one','block_exchange']:
  hist=Counter()
  for a in states:
   if name=='all':others=[b for b in states if a!=b]
   if name=='adjacent':others=[a^{i,i+1} for i in range(7) if (i in a)!=(i+1 in a)]
   if name=='lost_one':others=[a-{i} for i in a]
   if name=='block_exchange':others=[ids-a]
   for b in others:
    hist[frozenset(i for i,(x,y) in enumerate(zip(walk(a,pay),walk(b,pay))) if x!=y)]+=1
  scores[rule,name]={s:F(sum(n for changed,n in hist.items() if s&changed),sum(hist.values())) for s in allsets}
for r in csv.DictReader(open('stress.csv')):
 a=scores[r['reward'],r['errors']];n=int(r['pairs'])
 assert a[frozenset([7])]*n==int(r['end']) and a[frozenset([1,4])]*n==int(r['at_2_5'])
 assert max(v for k,v in a.items() if len(k)==int(r['reads']))*n==int(r['best'])
def show(s):return '-'.join(str(i+1) for i in sorted(s))
report=[]
for t in range(1,9):
 probes=[p for p in allsets if len(p)==t]
 best={k:max(a[p] for p in probes) for k,a in scores.items()}
 losses={p:max(best[k]-a[p] for k,a in scores.items()) for p in probes}
 for p in probes:
  worst=' '.join('/'.join(k) for k,a in scores.items() if best[k]-a[p]==losses[p])
  report.append([t,show(p),str(losses[p]),int(losses[p]==min(losses.values())),worst])
write('regret','reads schedule worst_gap optimal binding',report)
