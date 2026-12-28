"""Drop a pilot or distribution assumption one at a time."""
from bounds import *
from decision import negative
laws={'A':vertices()[14],'independent':independent(),'B':vertices()[21]}
laws['common_shock']=[F(9,10)*p+F(1,10)*(F(4,5) if k==0 else F(1,5) if k==10 else 0) for k,p in enumerate(independent())]
with open('alternatives.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['law','design','r','pair_bad','p_clean','risk_after_clean','expected_gain'])
    for name,p in laws.items():
        assert sum(p)==1 and sum(k*p[k] for k in K)==2
        both=sum(k*(k-1)*p[k] for k in K)/90
        for design in ('random','curated','sensitivity80'):
            for r in K:
                q=[p[k]*(int(k<=10-r) if design=='curated' else negative(k,r,F(4,5)) if design=='sensitivity80' else clean(k,r)) for k in K]
                if not sum(q):continue
                saving=sum(q[k]*(1200-600*k) for k in K)-20*r
                w.writerow([name,design,r,both,sum(q),sum(q[3:])/sum(q),saving])
