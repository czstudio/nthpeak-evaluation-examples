"""Citation-only diagnostics. Inputs never include questions or answers."""
import csv
from fractions import Fraction as F
from math import comb
from collections import Counter

def load():
    with open('positions.csv') as f:
        for r in csv.DictReader(f):
            pair=[(int(r['n'+j]),tuple(map(int,r['positions'+j].split()))) for j in '12']
            assert all(n>0 and len(g)>0 for n,g in pair)
            ok=all(0<=i<n for n,g in pair for i in g)
            assert ok==bool(int(r['valid']))
            if ok: yield r['id'],r['kind'],pair

def mark(pair,k):
    p=g=h=0
    random_all=F(1)
    expected=F(0)
    for n,ids in pair:
        m=min(n,k)
        p+=m
        g+=len(ids)
        h+=sum(i<m for i in ids)
        random_all*=F(comb(m,len(ids)),comb(n,len(ids)))
        expected+=F(m*len(ids),n)
    return [p,g,h,int(g==h),int(g==h==p),F(2*h,p+g),random_all,2*expected/(p+g)]

def report():
    data=list(load())
    assert len(data)==7404
    with open('budgets.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['kind','k','questions','sentences','gold','hits','complete','exact','macro_f1','random_complete','random_f1'])
        for kind in ('all','bridge','comparison'):
            subset=[p for _,t,p in data if kind in ('all',t)]
            for k in range(1,13):
                cols=list(map(sum,zip(*(mark(p,k) for p in subset))))
                w.writerow([kind,k,len(subset),*cols[:5],*[f'{float(a/len(subset)):.10f}' for a in cols[5:]]])
    with open('depth.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['id','kind','gold','min_prefix','exact_possible','extra_for_prefix','first_hits','first_random_complete'])
        for uid,t,pair in data:
            d=max(max(g) for _,g in pair)+1
            p,g,h,full,exact,*_=mark(pair,d)
            assert full
            w.writerow([uid,t,g,d,exact,p-g,mark(pair,1)[2],str(mark(pair,1)[6])])
if __name__=='__main__':report()
