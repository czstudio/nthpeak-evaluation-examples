"""Two controls. Same trial budget without early stopping, and random row deletion."""
from audit import design,tail
from replay import read,write,pct,F,sample
from math import comb,sqrt
r=sample('all','sonnet')
N=4*len(r);K=sum(x.bit_count() for x in r)
assert (N,K)==(1112,684)
rows=[]
for row in read('audit'):
    m=int(row['m'])
    if m not in [1,30,60,100,150,200,250,300,350,400,405,406,412,413,450,500,550,581]:continue
    b=int(row['runs'])
    c,size,power=design(N,K,b,667)
    assert tail(N,667,b,c)*20<=comb(N,b)<tail(N,667,b,c-1)*20
    rows.append([m,b,row['critical'],row['size_pct'],row['power_pct'],c,pct(size),pct(power)])
write('compare','added budget audit_min audit_size_pct audit_power_pct srs_min srs_size_pct srs_power_pct',rows)
rows=[]
for row in read('orders'):
    if row['order']!='p0123':continue
    a=sample(row['domain'],row['agent'])
    N=4*len(a);K=sum(x.bit_count() for x in a)
    b=int(row['runs']);y=int(row['passes'])
    prob=F(sum(comb(K,i)*comb(N-K,b-i) for i in range(max(0,b-N+K),y+1)),comb(N,b))
    rows.append([row['domain'],row['agent'],N,K,b,y,pct(K/N),pct(y/b),round(100*sqrt(K*(N-K)*(N-b)/(b*(N-1)*N*N)),6),format(float(prob),'.6g')])
write('deletion','domain agent panel passes retained observed random_expected_pct stopped_pct random_sd_pp random_cdf',rows)
