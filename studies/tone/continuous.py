"""Refine the peak near the finest winning bin. Numerical, no global certificate."""
import csv
from cmath import exp
from math import pi,sin,cos
from score import load
from run import BASES,OFFSETS,PHASES

def kernel(t):
    if abs(t)<1e-12:return 64+0j
    return exp(1j*pi*t*63/64)*sin(pi*t)/sin(pi*t/64)
def refine(f,j,k):
    z=exp(1j*pi*j/16)
    def value(x):
        return abs(z*kernel(f-x)+z.conjugate()*kernel(-f-x))/2
    a,b=(k-1)/128,(k+1)/128
    data=[cos(2*pi*f*i/64+pi*j/16) for i in range(64)]
    def slope(x):
        r=exp(-2j*pi*x/64)
        t=1
        y=dy=0j
        for i,v in enumerate(data):
            y+=v*t
            dy+=(-1j*i)*v*t
            t*=r
        return (dy*y.conjugate()).real
    assert slope(a)>0 and slope(b)<0
    for _ in range(48):
        mid=(a+b)/2
        if slope(mid)>0:a=mid
        else:b=mid
    peak=(a+b)/2
    assert abs(peak-k/128)<1/128 and value(peak)>=value(k/128)-1e-10
    return peak

tab=load()
with open('continuous.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['centihz','phase_index','refined_hz','peak_minus_truth','grid_minus_peak','refined_pass'])
    for base in BASES:
        for off in OFFSETS:
            h=base*100+off
            for j in PHASES:
                k=tab[1,h,j,'real',8192]
                a=refine(h/100,j,k)
                assert abs(abs(a-h/100)-0.01)>1e-6
                w.writerow([h,j,*[f'{0 if abs(v)<5e-7 else v:.6f}' for v in (a,a-h/100,k/128-a)],int(abs(a-h/100)<=0.01)])
