"""One-second matched-grid least squares. No intercept, no weighting."""
import csv
from math import pi,cos,sin,fsum
from cmath import exp
from run import FS,NFFT,transform,BASES,PHASES,OFFSETS
from score import load,passed

def gram(k):
    # cos^2, sin^2 and cos*sin via the double-angle identities.
    z=exp(4j*pi*k/NFFT)
    a=(1-z**FS)/(1-z)
    return (FS+a.real)/2,(FS-a.real)/2,a.imag/2

def projection(ab,d):
    cc,ss,cs=ab
    u,v=d.real,-d.imag
    return (ss*u*u-2*cs*u*v+cc*v*v)/(cc*ss-cs*cs)

def direct(h,j,k):
    phases=[2*pi*i*k/NFFT for i in range(FS)]
    x=[cos(2*pi*i*h/6400+pi*j/16) for i in range(FS)]
    a,b=list(map(cos,phases)),list(map(sin,phases))
    dot=lambda v,w:fsum(i*j for i,j in zip(v,w))
    u,v=dot(x,a),dot(x,b)
    return u,v,dot(a,a),dot(b,b),dot(a,b)

def main():
    tab=load()
    bins=range(1,NFFT//2)
    matrices=[None]+[gram(k) for k in bins]
    with open('fit.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['centihz','phase_index','peak','fit','peak_pass','fit_pass'])
        for base in BASES:
            for off in OFFSETS:
                h=100*base+off
                for j in PHASES:
                    x=[cos(2*pi*i*h/6400+pi*j/16) for i in range(FS)]
                    a=transform(x+[0.]*(NFFT-FS))
                    k=max(bins,key=lambda i:projection(matrices[i],a[i]))
                    p=tab[1,h,j,'real',NFFT]
                    assert p==max(bins,key=lambda i:abs(a[i]))
                    w.writerow([h,j,p,k,int(passed(h,NFFT,p)),int(passed(h,NFFT,k))])
    with open('trace.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['bin','hz','magnitude','cc','ss','cs','residual_energy'])
        for k in range(1016,1033):
            u,v,cc,ss,cs=direct(800,0,k)
            residual=32-projection((cc,ss,cs),complex(u,-v))
            w.writerow([k,k/128,*[f'{val:.9f}' for val in (abs(complex(u,v)),cc,ss,cs,abs(residual))]])
if __name__=='__main__':main()
