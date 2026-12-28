"""Independent set checks, nested prefix diagnosis, and costs by task family."""
import csv
from collections import Counter
from itertools import combinations
from fractions import Fraction
from score import load

data=list(load())
assert len(set(uid for uid,_,_ in data))==7404
with open('budgets.csv') as f:
    for r in csv.DictReader(f):
        k=int(r['k'])
        totals=Counter()
        for uid,t,pair in data:
            if r['kind'] not in ('all',t):continue
            gold={(j,i) for j,(_,g) in enumerate(pair) for i in g}
            sent={(j,i) for j,(n,_) in enumerate(pair) for i in range(min(n,k))}
            hits=len(sent&gold)
            totals.update(dict(questions=1,sentences=len(sent),gold=len(gold),hits=hits,complete=int(gold<=sent),exact=int(gold==sent),macro_f1=2*hits/(len(gold)+len(sent))))
        for name,v in totals.items():assert abs(float(r[name])-(v if name!='macro_f1' else v/totals['questions']))<1e-9

with open('structure.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['kind','shape','questions','shared_cost','separate_cost','gold_cost','first_exact','second_exact','both_exact','first_to_second_improved','first_to_second_tied','first_to_second_worse'])
    for kind in ['all','bridge','comparison']:
        buckets={}
        for uid,t,pair in data:
            if kind not in ('all',t):continue
            g=sum(len(ids) for _,ids in pair)
            separate=sum(max(ids)+1 for _,ids in pair)
            shared=sum(min(n,max(max(ids) for _,ids in pair)+1) for n,_ in pair)
            shape='shared' if g==shared else 'unequal' if g==separate else 'gap'
            def score(k):
                m=sum(min(n,k) for n,_ in pair)
                h=sum(i<k for _,ids in pair for i in ids)
                return Fraction(2*h,m+g)
            a,b=score(1),score(2)
            for key in (shape,'total'):
                counts=buckets.setdefault(key,[0]*10)
                values=[1,shared,separate,g,a==1,b==1,a==b==1,b>a,b==a,b<a]
                for j,x in enumerate(values): counts[j]+=x
        for key,v in sorted(buckets.items()):w.writerow([kind,key,*v])

# Enumerate every subset separately in each paragraph, then multiply the two rates.
checks=0
for uid,t,pair in data:
    for k in (1,2,3):
        p=Fraction(1)
        for n,g in pair:
            samples=list(combinations(range(n),min(k,n)))
            p*=Fraction(sum(set(g)<=set(s) for s in samples),len(samples))
        from score import mark
        assert p==mark(pair,k)[6]
        checks+=1
print(checks,'random coverage calculations checked')
