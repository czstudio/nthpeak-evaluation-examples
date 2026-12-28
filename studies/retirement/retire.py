"""Exact pilot-panel replay. Python 3.10+, no third-party dependencies."""
from pathlib import Path
from itertools import combinations
from math import comb
from collections import Counter
import json,csv,sys
root=Path(__file__).resolve().parent
def save(name,fields,rows):
 with (root/name).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(fields.split());w.writerows(rows)
def aggregate(raw):
 names=(root/'runs.txt').read_text().splitlines()
 data=[json.loads((raw/(n+'.json')).read_text()) for n in names]
 assert len(set(names))==len(data)==11 and len(data[0])==500
 assert all(d.keys()==data[0].keys() for d in data)
 buckets={}
 for issue in sorted(data[0]):
  records=[d[issue] for d in data]
  assert all(type(v['resolved'])==bool and type(v['api_calls'])==int and v['api_calls']>=0 for v in records)
  mask=''.join(str(int(v['resolved'])) for v in records)
  row=buckets.setdefault(mask,[0]*12)
  row[0]+=1
  for j,v in enumerate(records,1):row[j]+=v['api_calls']
 save('patterns.csv','winners issues '+' '.join(n.split('v2.0.0_')[1] for n in names),[(m,*buckets[m]) for m in sorted(buckets)])
def replay():
 with (root/'patterns.csv').open() as f:
  rows=csv.reader(f)
  names=next(rows)[2:]
  buckets=[({i for i,b in enumerate(m) if b=='1'},int(n),list(map(int,c))) for m,n,*c in rows]
 assert len(names)==11 and sum(n for _,n,_ in buckets)==500
 assert sum(sum(c) for _,_,c in buckets)==282053
 totals=Counter()
 for w,n,c in buckets:totals[len(w)]+=n
 assert totals[0]==59
 save('histogram.csv','solvers issues',sorted(totals.items()))
 panels=[];summary=[]
 for k in range(1,11):
  group=[]
  for pilot in combinations(range(11),k):
   omitted=[(w,n,c) for w,n,c in buckets if w.isdisjoint(pilot)]
   cut=sum(n for w,n,c in omitted)
   lost=sum(n for w,n,c in omitted if w)
   success=sum(len(w)*n for w,n,c in omitted)
   calls=sum(sum(c)-sum(c[i] for i in pilot) for w,n,c in omitted)
   hard=sum(sum(c)-sum(c[i] for i in pilot) for w,n,c in omitted if not w)
   solo=sum(n for w,n,c in omitted if len(w)==1)
   assert cut-lost==59 and success>=lost>=solo
   group.append((cut,lost,success,calls,hard,solo))
   panels.append((k,'|'.join(names[i] for i in pilot),*group[-1]))
  if k==3:
   pooled=sum(g[1] for g in group)/sum(g[0] for g in group)
   mean_share=sum(g[1]/g[0] for g in group)/len(group)
   assert round(100*pooled,1)==36.4 and round(100*mean_share,1)==35.9
   print('pooled, mean of panel shares',pooled,mean_share)
  N=comb(11,k)
  assert len(group)==N
  sums=[sum(col) for col in zip(*group)]
  assert sums[0]==sum(n*comb(11-s,k) for s,n in totals.items())
  assert sums[2]==sum(s*n*comb(11-s,k) for s,n in totals.items())
  # A winning submission is always outside a failed pilot. A losing one must
  # be explicitly kept out for its own calls to count as avoided.
  assert sums[3]==sum(calls*comb(11-len(w)-int(i not in w),k)
                       for w,n,c in buckets for i,calls in enumerate(c))
  summary.append((k,N,*sums,min(g[1] for g in group),max(g[1] for g in group)))
 save('panels.csv','k pilot retired hidden_issues hidden_successes calls_avoided calls_on_never_solved hidden_singletons',panels)
 save('summary.csv','k panels sum_retired sum_hidden_issues sum_hidden_successes sum_calls_avoided sum_calls_on_never_solved sum_hidden_singletons min_hidden max_hidden',summary)
 assert len(panels)==2046
if __name__=='__main__':
 if len(sys.argv)>1:aggregate(Path(sys.argv[1]))
 replay()
