"""All threshold decisions use integer arithmetic on the reported bin."""
import csv
from collections import defaultdict
from fractions import Fraction as F
from statistics import mean

def load():
    table={}
    with open('peaks.csv') as f:
        for s,h,j,m,n,k in list(csv.reader(f))[1:]:
            key=(int(s),int(h),int(j),m,int(n))
            assert key not in table
            table[key]=int(k)
    assert len(table)==30240
    return table

def error(h,n,k):return abs(F(64*k,n)-F(h,100))
def passed(h,n,k,t=1):return abs(6400*k-h*n)<=t*n

def main():
    tab=load()
    groups=defaultdict(list)
    for (s,h,j,m,n),k in tab.items():
        for band in ('all','integer' if h%100==0 else 'fractional'):
            groups[s,m,n,band].append((h,j,k))
    with open('scores.csv','w',newline='') as f,open('changes.csv','w',newline='') as g:
        w=csv.writer(f);v=csv.writer(g)
        w.writerow(['seconds','mode','nfft','group','cases','pass_001','pass_002','pass_005','pass_010','mae_hz','max_hz'])
        v.writerow(['seconds','mode','nfft','group','kept_pass','lost','gained','kept_fail','closer','same','farther'])
        for (s,m,n,b),rows in sorted(groups.items()):
            errors=[error(h,n,k) for h,j,k in rows]
            w.writerow([s,m,n,b,len(rows),*[sum(passed(h,n,k,t) for h,j,k in rows) for t in (1,2,5,10)],f'{float(mean(errors)):.9f}',float(max(errors))])
            if n==8192:continue
            a=[0]*7
            for h,j,k in rows:
                l=tab[s,h,j,m,n*2]
                a[2*int(not passed(h,n,k))+int(not passed(h,2*n,l))]+=1
                e,d=error(h,n,k),error(h,2*n,l)
                a[4+(d>=e)+(d>e)]+=1
            v.writerow([s,m,n,b,*a])
if __name__=='__main__':main()
