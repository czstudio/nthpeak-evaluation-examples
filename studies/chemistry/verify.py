import csv
from fractions import Fraction as F
from collections import Counter
counts=Counter()
seen=set()
for t,u,*flags in list(csv.reader(open('answers.csv',encoding='utf-8',newline='')))[1:]:
    n=F(t)*{'mol/L':10**9,'mmol/L':10**6,'µmol/L':1000,'μmol/L':1000}[u]
    assert n.denominator==1 and n in range(247000,253001,25)
    seen.add((u,n))
    truth=248000<=n<=252000
    scale={'mol/L':1000,'mmol/L':1}.get(u,.001)
    product=float(F.from_float(float(t))*F.from_float(float(scale)))
    binary=abs(F(product)-F(1,4))<=F(.002)
    assert list(map(int,flags))==[truth,F(248,1000)<=F(t)<=F(252,1000),247500<=n<=252500,binary]
    for j,r in enumerate(['ignore_unit','round_first','float_difference'],1):
        counts[u,r,int(flags[j])-truth]+=1
assert len(seen)==964
for u,r,a,b,n in list(csv.reader(open('grading.csv',encoding='utf-8',newline='')))[1:]:
    assert (int(a),int(b),int(n))==(counts[u,r,1],counts[u,r,-1],241)
