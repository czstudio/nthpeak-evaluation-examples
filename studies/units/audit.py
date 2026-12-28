"""Count diagnostic disagreements without interpreting grid frequencies as prevalence."""
import csv, math, sys
from decimal import Decimal as D
from fractions import Fraction as F
from collections import Counter
assert sys.float_info.mant_dig==53 and sys.float_info.radix==2
rows=list(csv.DictReader(open('boundaries.csv')))
assert len(rows)==6006
def verdict(r,p,a):
    return abs(p-r)<=max(a,0.01*abs(r))
def read(x,e):
    return float(D(x).scaleb(e))
with open('routes.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['unit','offset_pA','rows','direct_errors','scale_after_read_errors','one_ulp_errors','compare_endpoints_errors','exact_on_floats_errors','max_excess_steps'])
 for name,e in [('nA',0),('uA',-3),('A',-9)]:
  for step in [-1,0,1]:
   counts=Counter()
   for row in rows:
    if D(row['offset_nA'])*1000!=step:continue
    r,p,a=(read(x,e) for x in (row['ref_nA'],row['out_nA'],'2'))
    truth=step<=0
    lim=max(a,.01*r);err=abs(p-r)
    tests=[verdict(r,p,a),verdict(r*10**(-e),p*10**(-e),2),err<=math.nextafter(lim,math.inf),r-lim<=p<=r+lim,abs(F(p)-F(r))<=max(F(a),F(r)/100)]
    assert tests[0]==(row[name][0]=='1')
    for j,v in enumerate(tests):counts[j]+=v!=truth
    counts['n']+=1
    if not step:counts['max']=max(counts['max'],round((err-lim)/math.ulp(lim)))
   w.writerow([name,step,counts['n'],*[counts[i] for i in range(5)],counts['max'] if step==0 else ''])
with open('pairs.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['unit','lower_pass','upper_pass','both','lower_only','upper_only','neither'])
 for name in ['nA','uA','A']:
    pairs=[(rows[i+1][name][0],rows[i+4][name][0]) for i in range(0,len(rows),6)]
    c=Counter(x+y for x,y in pairs)
    w.writerow([name,c['11']+c['10'],c['11']+c['01'],c['11'],c['10'],c['01'],c['00']])
with open('own.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['rule','side','decimal_endpoints','unit_flips','nA_errors','uA_errors','A_errors'])
 for rule in ['max','add','sym']:
  for side in [-1,1]:
   errors=[0]*3;n=flips=0
   for r in range(1001):
    # For p>=r and r>=0, p-r <= .01*p iff p-r <= r/99.
    delta={'max':max(F(2),F(r,100)),'add':2+F(r,100),'sym':max(F(2),F(r,99 if side>0 else 100))}[rule]
    p=r+side*delta
    if 1000%p.denominator:continue
    vals=[];n+=1
    for i,e in enumerate([0,-3,-9]):
     a,b,t=read(r,e),read(D(p.numerator)/D(p.denominator),e),read(2,e)
     v={'max':verdict(a,b,t),'add':abs(a-b)<=t+0.01*a,'sym':math.isclose(a,b,abs_tol=t,rel_tol=.01)}[rule]
     errors[i]+=not v;vals.append(v)
    flips+=len(set(vals))>1
   w.writerow([rule,side,n,flips,*errors])
