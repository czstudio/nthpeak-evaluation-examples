"""Exact vertices for the count of affected templates. Standard library only."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
import csv
K=range(11)
MU=F(2)
M2=F(28,5)
def vertices():
    found=set()
    for t in combinations(K,3):
        p=[F(0)]*11
        for i in t:
            j,k=[a for a in t if a!=i]
            p[i]=(M2-(j+k)*MU+j*k)/((i-j)*(i-k))
        if min(p)<0:continue
        assert sum(p)==1 and sum(k*p[k] for k in K)==MU
        assert sum(k*(k-1)*p[k] for k in K)==F(18,5)
        found.add(tuple(p))
    return sorted(found)
def independent():
    return tuple(F(comb(10,k)*4**(10-k),5**10) for k in K)
def clean(k,r):return F(comb(10-k,r),comb(10,r))
def metrics(p,r,limit=2):
    joint=[p[k]*clean(k,r) for k in K]
    prob=sum(joint)
    if not prob:return None
    post=[q/prob for q in joint]
    return [prob,sum(post[limit+1:]),sum(k*post[k] for k in K),sum(max(k-limit,0)*post[k] for k in K)]
def main():
    vs=vertices()
    laws={'V%02d'%i:p for i,p in enumerate(vs)}
    laws['independent']=independent()
    with open('laws.csv','w',newline='') as f,open('pilots.csv','w',newline='') as g,open('bounds.csv','w',newline='') as h:
        w,v,b=csv.writer(f),csv.writer(g),csv.writer(h)
        w.writerow(['law',*K]);v.writerow(['law','clean_templates','p_clean','p_over_given_clean','mean_k_given_clean','excess_units_given_clean'])
        b.writerow(['clean_templates','limit','eligible_vertices','min_law','min_risk','independent','max_law','max_risk'])
        for name,p in laws.items():
            w.writerow([name,*p])
            for r in K:
                a=metrics(p,r)
                if a:v.writerow([name,r,*a])
        for r in K:
            for limit in range(1,6):
                vals=[(a[1],name) for name,p in laws.items() if name!='independent' and (a:=metrics(p,r,limit))]
                lo,hi=min(vals),max(vals)
                b.writerow([r,limit,len(vals),lo[1],lo[0],metrics(independent(),r,limit)[1],hi[1],hi[0]])
if __name__=='__main__':main()
