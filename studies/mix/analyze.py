"""Exact count recovery and historical weighting comparisons. Python 3.10+."""
from pathlib import Path
import csv,itertools,collections
from fractions import Fraction as F
from decimal import Decimal
root=Path(__file__).parent
def emit(file,cols,rows):
 with (root/(file+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
def recover(n,x):
 h=Decimal(x)*100
 assert int(h)==h
 # Include both rounding boundaries. Reject any ambiguous row.
 c=[i for i in range(n+1) if 2*abs(10000*i-int(h)*n)<=n]
 assert len(c)==1,(n,x,c)
 return c[0]
def sign(x):return int(x>0)-int(x<0)
data=list(csv.DictReader((root/'scores.csv').open()))
names=list(data[0])[2:];S=[r['subfield'] for r in data];N=[int(r['n']) for r in data]
T=sum(N);K=len(N)
assert T==26529 and K==len(set(S))==285 and len(names)==75
C={m:[recover(n,r[m]) for n,r in zip(N,data)] for m in names}
tot={m:sum(C[m]) for m in names}
macro={m:sum(F(c,n) for c,n in zip(C[m],N))/K for m in names}
def rank(table,m):return 1+sum(x>table[m] for x in table.values())
def pct(x):return f'{float(100*x):.8f}'
def compare(a,b):
 diff=[x-y for x,y in zip(C[a],C[b])]
 return sum(diff),sum(d>0 for d in diff),sum(d==0 for d in diff),sum(d<0 for d in diff),sum(abs(d)for d in diff),sum(min(x+y,2*n-x-y)for x,y,n in zip(C[a],C[b],N))
def run():
 emit('ranks','model correct pooled_pct equal_pct pooled_rank equal_rank',[[m,tot[m],pct(F(tot[m],T)),pct(macro[m]),rank(tot,m),rank(macro,m)]for m in names])
 rows=[]
 for a,b in itertools.combinations(names,2):
  gap,*rest=compare(a,b);g=macro[a]-macro[b]
  rows.append([a,b,gap,pct(g),*rest,'reversed' if gap*g<0 else 'tied' if not gap*g else 'same'])
 emit('pairs','a b gap equal_gap_pp a_wins ties b_wins min_discordant max_discordant order',rows)
 print(collections.Counter(r[-1]for r in rows))
 a,b=names[2],names[1]
 d=[x-y for x,y in zip(C[a],C[b])]
 m=macro[a]-macro[b];g=F(sum(d),T);alpha=g/(g-m)
 print('focus',a,b,compare(a,b),pct(m),float(alpha),min(N),max(N))
 rows=[]
 for s,n,x,y,z in zip(S,N,C[a],C[b],d):
  rows.append([s,n,x,y,z,pct(F(z,n)),int(sum(d)-z),abs(z),min(x+y,2*n-x-y)])
 emit('focus','subfield n o1 zero gap gap_pp omit_gap min_discordant max_discordant',rows)
 print('omit',collections.Counter(sign(r[6]) for r in rows))
 print('extremes',min(rows,key=lambda r:float(r[5])),max(rows,key=lambda r:float(r[5])))
 print('largest',min(rows,key=lambda r:r[4]),max(rows,key=lambda r:r[4]))
 scenarios=[]
 for j in range(1001):
  t=F(j,1000);x=(1-t)*g+t*m
  scenarios.append([j,pct(x),sign(x)])
 emit('path','per_mille_equal gap_pp sign',scenarios)
if __name__=='__main__':run()
