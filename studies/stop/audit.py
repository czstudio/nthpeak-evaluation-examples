"""Exact finite-population audit of unused trial slots after a first pass."""
from math import comb,sqrt
from replay import read,write,sample,pct,F
def tail(M,K,m,x):
    return sum(comb(K,i)*comb(M-K,m-i) for i in range(max(0,x,m-M+K),min(m,K)+1))
def design(M,K,m,null):
    den=comb(M,m)
    crit=m+1
    p0=p1=0
    for x in range(m,-1,-1):
        p0+=comb(null,x)*comb(M-null,m-x)
        if p0*20>den:break
        crit=x
        p1+=comb(K,x)*comb(M-K,m-x)
    return crit,F(tail(M,null,m,crit),den),F(p1,den)
def main():
    results=[];hazards=[]
    for row in read('orders'):
        if row['order']!='p0123':continue
        domain,agent=row['domain'],row['agent']
        masks=sample(domain,agent)
        N=len(masks)*4
        S=int(row['passes'])
        M=N-int(row['runs'])
        K=sum(x.bit_count() for x in masks)-S
        null=(3*N-1)//5-S
        for j in range(4):
            risk=[x for x in masks if not (x & ((1<<j)-1))]
            passes=sum((x>>j)&1 for x in risk)
            assert passes==int(row['at'+str(j+1)])
            hazards.append([domain,agent,j+1,len(risk),passes,pct(passes/len(risk)),sum((x>>j)&1 for x in masks),len(masks)])
        if domain!='all' or agent!='sonnet':continue
        for m in range(1,M+1):
            crit,size,power=design(M,K,m,null)
            var=F(K*(M-K)*(M-m),m*(M-1)*N*N)
            results.append([N,S,M,K,null,m,crit,pct(size),pct(power),round(100*sqrt(var),6),N-M+m])
    write('audit','panel observed missing hidden_passes null_max m critical size_pct power_pct sd_pp runs',results)
    write('hazards','domain agent slot remaining passes conditional_pct unfiltered_passes n',hazards)
if __name__=='__main__':main()
