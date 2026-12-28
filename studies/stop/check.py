"""Check replay by counting subsets from per-task totals, then check audits."""
from math import comb
from replay import *
from audit import tail
out=[]
for row in read('summary'):
    d,a,k=row['domain'],row['agent'],int(row['cap'])
    masks=sample(d,a)
    n=len(masks)
    # q[j] is the share of tasks still unsolved after j draws, averaged over orders.
    q=[F(sum(comb(4-x.bit_count(),j) for x in masks),n*comb(4,j)) for j in range(k+1)]
    runs=sum(q[:-1]);done=1-q[-1]
    macro=sum((q[j-1]-q[j])/j for j in range(1,k+1))
    assert int(row['runs'])==runs*n*int(row['orders'])
    assert int(row['passes'])==done*n*int(row['orders'])
    assert pct(macro)==float(row['macro']) and pct(done/runs)==float(row['stacked'])
    if k==4:
        for j in range(5):
            count=sum(x.bit_count()==j for x in masks)
            wait=F(5,j+1) if j else F(4)
            out.append([d,a,j,count,str(wait),pct(count*wait/(runs*n)),pct(F(count,n))])
for r in read('audit'):
    M,K,m,null,c=[int(r[z]) for z in ['missing','hidden_passes','m','null_max','critical']]
    den=comb(M,m)
    def cdf(g,t):
        return sum(comb(g,i)*comb(M-g,m-i) for i in range(max(0,m-M+g),min(t,g,m)+1))
    assert 20*cdf(null,c-1)>=19*den>20*cdf(null,c-2)
    assert pct(1-F(cdf(K,c-1),den))==float(r['power_pct'])
write('exposure','domain agent successes tasks mean_rows share_rows_pct share_tasks_pct',out)
