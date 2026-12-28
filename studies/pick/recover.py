"""Reconstruct integer margins and all compatible success histograms."""
from fractions import Fraction as F
import csv
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def write(name,header,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
def val(x):return round(float(x),7)
def count(p,n):
    options=[x for x in range(n+1) if abs(100*x-F(p)*n)<=F(n,200)]
    assert len(options)<=1
    return options[0] if options else None
def hist(s,u):
    for t in range(max(0,s-2*u),(s-u)//2+1):
        yield (338-u,2*u-s+t,s-u-2*t,t)
def main():
    margins=[];rows=[];limits=[]
    for r in read('table'):
        model=r['model']
        s,u,e,m,h=[count(r[k],n) for k,n in zip(('average','covered','easy','medium','hard'),(1014,338,387,477,150))]
        margins.append([model,s,u,e,m,h,'match' if None not in (e,m,h) and e+m+h==s else 'check'])
        options=list(hist(s,u))
        for a,b,c,d in options:
            assert min(a,b,c,d)>=0 and a+b+c+d==338 and b+2*c+3*d==s and b+c+d==u
            rows.append([model,a,b,c,d,val(F(s,3)),val(u-F(b,3)),u,c+d])
        limits.append([model,len(options),s,u,*[x for j in (1,2,3) for x in [min(r[j] for r in options),max(r[j] for r in options)]],val(u-F(options[-1][1],3)),val(u-F(options[0][1],3))])
    write('margins','model trial_passes tasks_covered easy medium hard difficulty_check',margins)
    write('histograms','model zero one two three random one_check coverage majority_count',rows)
    write('limits','model histograms passes coverage one_low one_high two_low two_high three_low three_high check_low check_high',limits)
if __name__=='__main__':main()
