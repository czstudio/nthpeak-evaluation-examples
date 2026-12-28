"""Direct archive check and exact expected effect after conditional label shuffling."""
from fractions import Fraction as F
from pathlib import Path
import itertools,collections,math,csv,sys,json,statistics
root=Path(__file__).resolve().parent
def pct(x):return f'{float(x*100):.6f}'
def group_counts(raw):
 runs=(root/'../retirement/runs.txt').read_text().splitlines()
 m={r.split('v2.0.0_')[1]:json.loads((raw/(r+'.json')).read_text()) for r in runs}
 rows=collections.Counter()
 for key in sorted(next(iter(m.values()))):
  rows[key.rsplit('-',1)[0],''.join(str(int(m[r][key]['resolved'])) for r in m)]+=1
 with (root/'strata.csv').open('w',newline='') as h:
  w=csv.writer(h,lineterminator='\n')
  w.writerow(['repository','issues',*m])
  for (r,bits),n in sorted(rows.items()):w.writerow([r,n,*bits])
if len(sys.argv)>1:group_counts(Path(sys.argv[1]))
data=collections.defaultdict(list)
with (root/'strata.csv').open() as f:
 rd=csv.reader(f); names=next(rd)[2:]
 for r,n,*bits in rd:data[r].extend([tuple(map(int,bits))]*int(n))
assert len(names)==11 and len(data)==12 and sum(map(len,data.values()))==500
out={(a,b,int(k)):row for a,b,k,*row in list(csv.reader((root/'results.csv').open()))[1:]}
cells={(a,b,r):list(map(int,row)) for a,b,r,*row in list(csv.reader((root/'counts.csv').open()))[1:]}
def mean(xs):return sum(xs)/len(xs)
rows=[];moves=[]
for i,j in itertools.permutations(range(11),2):
 a,b=names[i],names[j]
 effects=[F(0)]*4
 observations=[]; flips=[F(0)]*4;singletons=[0]*4
 for r,xs in data.items():
  n=len(xs)
  A=sum(x[i] for x in xs);B=sum(x[j] for x in xs);Z=sum(x[i]*x[j] for x in xs)
  assert [n-A-B+Z,B-Z,A-Z,Z]==cells[a,b,r]
  observations.append((n,A,B,Z))
  if n==1:
   singletons=[v+1 for v in singletons];continue
  for mode in range(4):
   blocks=collections.defaultdict(list)
   for t,x in enumerate(xs):
    h=sum(x)-x[i]-x[j]
    blocks[[0,h//3,h,t][mode]].append(x)
   for g in blocks.values():
    u=sum(x[i] for x in g)
    flips[mode]+=F(2*u*(len(g)-u),len(g))
    singletons[mode]+=int(len(g)==1)
   joint=sum(F(sum(x[i] for x in g)*sum(x[j] for x in g),len(g)) for g in blocks.values())
   effects[mode]+=(n*joint-A*B)/((n-1)*500)
 assert effects[0]==0 and pct(effects[-1])==out[a,b,2][-1]
 rows.append([a,b,*effects]);moves.append((flips,singletons))
 for k in [1,2,3,5]:
  ps=[]
  for n,A,B,Z in observations:
   # Explicitly sum the hypergeometric masses for every possible number of A successes.
   d=min(n,k)
   p=F(0)
   for h in range(d+1):
    ways=math.comb(A,h)*math.comb(n-A,d-h)
    if ways:p+=F(ways,math.comb(n,d))*(F(Z,A) if h else F(B-Z,n-A))
   ps.append(p)
  # Integer probability polynomial for total *failed* weight. Truncate above 100.
  poly={0:1};den=1
  for (n,*_),p in zip(observations,ps):
   new=collections.Counter()
   for u,v in poly.items():
    new[u]+=v*p.numerator
    if u+n<=100:new[u+n]+=v*(p.denominator-p.numerator)
   poly=new;den*=p.denominator
  calc=[sum(o[0]*p for o,p in zip(observations,ps))/500,mean(ps),F(sum(poly.values()),den)]
  assert list(map(pct,calc))==out[a,b,k][:3]
print('1320 tables and 440 rows checked')
with (root/'controls.csv').open('w',newline='') as h:
 w=csv.writer(h,lineterminator='\n')
 w.writerow(['screen','buyer','repo_shuffle_pp','coarse_shuffle_pp','exact_shuffle_pp','observed_pp'])
 for a,b,*vals in rows:w.writerow([a,b,*map(pct,vals)])
for idx in range(2,6):
 vals=[r[idx] for r in rows]
 print(['repo','coarse','exact','observed'][idx-2],'min mean max',*[pct(fn(vals)) for fn in [min,mean,max]])
print('leave one submission out',*[pct(mean([r[-1] for r in rows if name not in r[:2]])) for name in names])
print('mean residual',pct(mean([r[-1]-r[-2] for r in rows])))

for m in range(3):print("shuffle",["repo","coarse","exact"][m],"mean changed flags, singleton issues",*[round(float(mean([v[t][m] for v in moves])),3) for t in (0,1)])

# Labels refer to the model names in this roster, not ownership of a submission.
def family(name):return name.split('-')[0]
for same in (True,False):
 subset=[d for a,b,_,_,_,d in rows if a<b and (family(a)==family(b))==same]
 print('same prefix' if same else 'different prefix',len(subset),pct(mean(subset)))
