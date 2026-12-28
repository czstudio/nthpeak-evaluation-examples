"""Exact random-order accounting from the anonymous (graded, accepted) histogram."""
import csv
from fractions import Fraction as F
from math import comb
def load():
    with open('histogram.csv') as f:
        return [(int(r['graded']),int(r['accepted'])) for r in csv.DictReader(f) for _ in range(int(r['libraries']))]
def write(name,head,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)
def survive(n,a,k):
    m=min(k,n)
    return F(comb(a,m),comb(n,m))
def val(x):return round(float(x),7)
def main():
    data=load();N=len(data)
    assert N==150 and sum(n for n,a in data)==10234
    full=sum(n==a for n,a in data)
    assert full==7
    scanned=[F(0)]*N
    rows=[];by=[];curve=[]
    for k in range(max(n for n,a in data)+1):
        p=[survive(n,a,k) for n,a in data];total=sum(p)
        extra=sum(x for x,(n,a) in zip(p,data) if n>k)
        rows.append([k,*map(val,[total,total-full,100*total/N,100*full/total,100*(total-full)/(N-full),sum(scanned),extra])])
        if k in [1,2,3,5,10,20,30,50,100]:
            eligible=[(n,a) for n,a in data if n>=k]
            L=len(eligible)
            avg=sum(F(a,n) for n,a in eligible)/L
            curve.append([k,L,*map(val,[100*avg,100*avg**k,100*sum(F(a,n)**k for n,a in eligible)/L,100*sum(survive(n,a,k) for n,a in eligible)/L])])
            for lo,hi in [(0,0),(1,1),(2,5),(6,10),(11,999)]:
                selected=[x for x,(n,a) in zip(p,data) if lo<=n-a<=hi]
                by.append([k,lo,hi,len(selected),val(sum(selected)),val(100*sum(selected)/total)])
        scanned=[s+(x if n>k else 0) for s,x,(n,a) in zip(scanned,p,data)]
    write('screen','cap green incomplete_green green_pct complete_given_green_pct green_given_incomplete_pct inspected next_inspections',rows)
    write('groups','cap min_failed max_failed libraries green share_green_pct',by)
    write('means','cap eligible avg_pct power_of_mean_pct mean_of_powers_pct distinct_pct',curve)
    effort=[]
    for label,pairs in [('complete',[(n,a) for n,a in data if n==a]),('one_miss',[(n,a) for n,a in data if n-a==1]),('other',[(n,a) for n,a in data if n-a>1]),('all',data)]:
        effort.append([label,len(pairs),sum(n for n,a in pairs),sum(n if n==a else 1 for n,a in pairs),val(sum(n if n==a else F(n+1,n-a+1) for n,a in pairs)),sum(min(n,a+1) for n,a in pairs)])
    write('effort','group libraries full_scan best_order mean_order worst_order',effort)
if __name__=='__main__':main()
