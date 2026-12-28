"""Synthetic peak-bin experiment. No packages, randomness or files as inputs."""
import csv
from math import pi,cos,sin
from cmath import exp
from functools import lru_cache

FS=64
NFFT=8192
BASES=(1,2,4,8,12)
OFFSETS=(0,2,7,17,31,47)
PHASES=range(16)
MODES=('real','hann','complex')
DURATIONS=(1,2,4)
LENGTHS=(64,128,256,512,1024,2048,4096,8192)

@lru_cache(None)
def roots(n):
    return [exp(-2j*pi*k/n) for k in range(n//2)]

def transform(x):
    n=len(x)
    if n==1:return x
    a,b=transform(x[::2]),transform(x[1::2])
    products=[v*w for v,w in zip(b,roots(n))]
    return [u+v for u,v in zip(a,products)]+[u-v for u,v in zip(a,products)]

def records():
    # Basis transforms of the complex positive and negative rotating components.
    for secs in DURATIONS:
        n=secs*FS
        for base in BASES:
            for off in OFFSETS:
                f=base*100+off
                for window in ('box','hann'):
                    x=[exp(2j*pi*f*i/(100*FS))*(1 if window=='box' else (1-cos(2*pi*i/n))/2) for i in range(n)]
                    pos=transform(x+[0j]*(NFFT-n))
                    for mode in (('real','complex') if window=='box' else ('hann',)):
                        for j in PHASES:
                            z=exp(1j*pi*j/16)
                            mags=[0.0]+[abs(z*pos[k] if mode=='complex' else (z*pos[k]+(z*pos[-k]).conjugate())/2) for k in range(1,NFFT//2)]
                            for length in LENGTHS:
                                if length<n:continue
                                step=NFFT//length
                                candidates=range(step,NFFT//2,step)
                                k=max(candidates,key=mags.__getitem__)
                                runner=max(mags[i] for i in candidates if i!=k)
                                assert mags[k]-runner>1e-9
                                yield secs,f,j,mode,length,k//step

if __name__=='__main__':
    with open('peaks.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['seconds','centihz','phase_index','mode','nfft','bin'])
        w.writerows(records())
