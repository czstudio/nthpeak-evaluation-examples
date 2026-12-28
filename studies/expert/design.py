"""Design a diagnostic exercise for a fictional expense policy. No real vendors evaluated."""
from datetime import datetime,timedelta,timezone
from itertools import product,combinations
from collections import Counter
from math import comb
import csv,sys
wide="--wide" in sys.argv
prefix="wide-" if wide else ""
cut=datetime(2027,1,1,tzinfo=timezone.utc)
# Purchase is otherwise eligible. Manager approval required strictly above USD 500.
# Receipt time is a distractor; a late receipt is independently allowed in this toy policy.
rules=['contract','at_least','always_require','ignore_approval','inclusive','local_clock','receipt_clock','missing_hold','missing_include','ask_before_amount','reverse_offset']
def classify(rule,cents,dt,receipt):
    if rule=='ask_before_amount' and dt is None:return 'A'
    if rule=='ignore_approval':return 'I'
    if rule!='always_require' and cents < (50000 if rule=='at_least' else 50001):return 'I'
    if rule=='receipt_clock':dt=receipt
    if dt is None:return {'missing_hold':'H','missing_include':'I'}.get(rule,'A')
    if rule=='local_clock':dt=dt.replace(tzinfo=timezone.utc)
    if rule=='reverse_offset':dt=dt.replace(tzinfo=timezone.utc)+dt.utcoffset()
    return 'I' if (dt<=cut if rule=='inclusive' else dt<cut) else 'H'
def generate():
 for cents,t,receipt in product([49999,50000,50001,62000],[(None,0)]+list(product(([-90,-30,0,30,90] if wide else [-30,0,30]),[-60,0,60])),[-30,30]):
    dt=None if t[0] is None else (cut+timedelta(minutes=t[0])).astimezone(timezone(timedelta(minutes=t[1])))
    rt=cut+timedelta(minutes=receipt)
    yield (cents,dt.isoformat() if dt else '',rt.isoformat()),tuple(classify(r,cents,dt,rt) for r in rules)
cases=list(generate())
pairs=list(combinations(range(len(rules)),2))
full=(1<<len(pairs))-1
def mask(v):return sum(1<<k for k,(i,j) in enumerate(pairs) if v[i]!=v[j])
masks=[mask(v) for _,v in cases]
with open(prefix+'cases.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['id','cents','approval','receipt',*rules])
 for i,(key,v) in enumerate(cases):w.writerow([i,*key,*v])
# Count subsets by size and detectable rule pairs. Each of the row IDs has equal sampling weight.
dp=[Counter() for i in range(13)];dp[0][0]=1
for m in masks:
 for k in range(12,0,-1):
    for x,n in dp[k-1].items():dp[k][x|m]+=n
with open(prefix+'power.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['draw','panels','separate_all','distinguish_contract','fraction_all','fraction_contract'])
 target=(1<<(len(rules)-1))-1
 for k,d in enumerate(dp):
    total=comb(len(cases),k);assert sum(d.values())==total
    good=sum(n for x,n in d.items() if (x&target)==target)
    w.writerow([k,total,d[full],good,d[full]/total,good/total])
unique={m:masks.index(m) for m in set(masks) if m}
print(len(cases),len(unique),len(dp[-1]))
def solve(target):
 for k in range(1,13):
    if not any((x&target)==target for x in dp[k]):continue
    for chosen in combinations(sorted(unique.values()),k):
        union=0
        for i in chosen:union|=masks[i]
        if (union&target)==target:return chosen
for goal in (target,full):
 choice=solve(goal);print('Minimum diagnostic set',choice)
 if choice:
    for i in choice:print(i,cases[i])
 else:
    print('Indistinguishable pairs',[(rules[i],rules[j]) for i,j in pairs if all(v[i]==v[j] for _,v in cases)])
