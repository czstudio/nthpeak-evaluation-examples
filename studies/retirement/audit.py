"""Compare two randomized audit designs for a fixed retrospective pilot."""
import csv,math,json,sys,statistics
from fractions import Fraction as F
from pathlib import Path
root=Path(__file__).resolve().parent
with (root/'patterns.csv').open() as stream:
 reader=csv.reader(stream);names=next(reader)[2:]
 pilot=[names.index(m) for m in ['claude-4-5-opus-high','gemini-3-flash-high','minimax-2-5-high']]
 cells=[(m,int(n),list(map(int,c))) for m,n,*c in reader if all(m[i]=='0' for i in pilot)]
N=sum(n for _,n,c in cells)
R=len(names)-len(pilot)
assert (N,R)==(80,8)
counts=[sum(n for m,n,c in cells if m.count('1')==j) for j in range(R+1)]
wins=sum(j*n for j,n in enumerate(counts))
assert wins==33
calls=sum(x for m,n,c in cells for i,x in enumerate(c) if i not in pilot)
assert calls==39412
def design(depth):
 issues=40//depth
 assert issues*depth==40
 miss=[F(math.comb(R-j,depth),math.comb(R,depth)) for j in range(R+1)]
 # Coefficient of x^issues in the product of (1+miss_i*x).
 coeff=[F(1)]+[F(0)]*issues
 for n,p in zip(counts,miss):
  for _ in range(n):
   for k in range(issues,0,-1):coeff[k]+=p*coeff[k-1]
 none=coeff[issues]/math.comb(N,issues)
 seen=sum(n*(1-p) for n,p in zip(counts,miss))*F(issues,N)
 inclusion=F(issues*depth,N*R)
 return [issues,depth,float(seen),float(1-none),float(wins*inclusion),float(calls*inclusion)]
def call_sd(raw):
 # Conditional variance within sampled issues plus variance of issue means.
 runs=(root/'runs.txt').read_text().splitlines()
 data=[json.loads((raw/(m+'.json')).read_text()) for m in runs]
 grid=[[r[i]['api_calls'] for j,r in enumerate(data) if j not in pilot]
       for i in sorted(data[0]) if not any(data[j][i]['resolved'] for j in pilot)]
 assert len(grid)==N and sum(map(sum,grid))==calls
 between=statistics.variance([statistics.mean(row) for row in grid])
 within=statistics.mean(statistics.variance(row) for row in grid)
 return between,within
if len(sys.argv)>1:
 between,within=call_sd(Path(sys.argv[1]))
 (root/'moments.json').write_text(json.dumps([between,within])+'\n')
between,within=json.loads((root/'moments.json').read_text())
rows=[design(d) for d in [1,2,4,8]]
assert rows[0][2]==33/16 and rows[-1][2]==21/16
assert abs(rows[-1][3]-(1-math.comb(59,5)/math.comb(80,5)))<1e-14
for row in rows:
 n,d=row[:2]
 row.append(math.sqrt(d*d*n*(1-n/N)*between + n*d*(1-d/R)*within))
assert [round(x[-1]) for x in rows]==[216,238,278,344]
# Independent inclusion-exclusion across the 21 tickets with any winners.
# The chance that a specific group of k tickets is in a 40-ticket draw
# is C(40,k)/C(80,k). Conditional hit probabilities multiply across tickets.
e=[F(1)]
for j,num in enumerate(counts[1:],1):
 for _ in range(num):
  e.append(F(0))
  for i in range(len(e)-1,0,-1):e[i]+=e[i-1]*F(j,R)
any_hit=sum((-1)**(k+1)*F(math.comb(40,k),math.comb(N,k))*e[k] for k in range(1,len(e)))
assert float(any_hit)==rows[0][3] and round(100*float(any_hit),2)==89.59
with (root/'audit.csv').open('w',newline='') as stream:
 w=csv.writer(stream,lineterminator='\n')
 w.writerow(['issues','submissions_per_issue','expected_distinct_recoveries','probability_any','expected_successes','expected_calls','sd_calls'])
 w.writerows(rows)
print('retired issues by number of hidden successes (0 to 8)',counts)
