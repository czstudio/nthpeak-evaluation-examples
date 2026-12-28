"""Recompute all 55 paired tables. No external dependencies."""
from pathlib import Path
import csv,itertools
root=Path(__file__).resolve().parent
with (root.parent/'retirement/patterns.csv').open() as f:
 reader=csv.reader(f)
 names=next(reader)[2:]
 rows=[(bits,int(n)) for bits,n,*_ in reader]
assert all(len(bits)==len(names)==11 and set(bits)<=set('01') for bits,n in rows)
N=sum(n for _,n in rows)
assert N==500
with (root.parent/'retirement/sources.csv').open() as f:
 totals={r['submission'].split('mini-v2.0.0_')[1]:int(r['resolved']) for r in csv.DictReader(f)}
out=[]
for i,j in itertools.combinations(range(len(names)),2):
 if totals[names[i]]<totals[names[j]]: i,j=j,i
 both,a,b,none=[sum(n for bits,n in rows if bits[i]+bits[j]==pair) for pair in ['11','10','01','00']]
 assert both+a==totals[names[i]] and both+b==totals[names[j]] and both+a+b+none==N
 out.append([names[i],names[j],both,a,b,none,a-b,a+b,both+a+b,b/(b+none),b/(a+b)])
out.sort(key=lambda r:(r[6],r[0],r[1]))
with (root/'pairs.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('A,B,both,A_only,B_only,neither,net,disagree,union,B_given_A_miss,selector_error_break_even'.split(','))
 w.writerows(out)
for k in (5,10,20,500):
 s=[r for r in out if r[6]<=k]
 print(k,len(s),sorted(r[7] for r in s),sum(r[4] for r in s))
print(*out[:5],sep='\n')
trio=['gemini-3-flash-high','minimax-2-5-high','claude-4-6-opus']
idx=list(map(names.index,trio))
with (root/'trio.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(trio+['issues'])
 for key in itertools.product('01',repeat=3):
  count=sum(n for bits,n in rows if tuple(bits[i] for i in idx)==key)
  print(key,count)
  w.writerow([*key,count])
from collections import Counter
observed=Counter()
for bits,n in rows:observed[''.join(bits[i] for i in idx)]+=n
def margins(c):
 return tuple(sum(n for k,n in c.items() if k[i]+k[j]==v) for i,j in itertools.combinations(range(3),2) for v in ('00','01','10','11'))
with (root/'compatible.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['triple','union','extra_C',*['n'+k for k in sorted(observed)]])
 valid=[]
 for t in range(N+1):
  c={k:n+(t-observed['111'])*(1 if k.count('1')%2 else -1) for k,n in observed.items()}
  if min(c.values())<0:continue
  assert margins(c)==margins(observed) and sum(c.values())==N
  w.writerow([t,N-c['000'],c['001'],*[c[k] for k in sorted(c)]])
  valid.append(t)
 assert valid==list(range(318,347))
