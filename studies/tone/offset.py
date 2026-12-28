"""Follow-up on an unmodeled constant. Same one-second grid, one signal per row."""
import csv
from math import pi,cos,fsum
from cmath import exp
from run import NFFT,FS,transform,BASES,OFFSETS,PHASES
from fit import gram,projection
from score import passed

bins=range(1,NFFT//2)
mat=[None]+[gram(k) for k in bins]
ones=transform([1.]*64+[0.]*(NFFT-64))
centered=[None]
for k in bins:
    a,b,c=mat[k]
    u,v=ones[k].real,-ones[k].imag
    centered.append((a-u*u/FS,b-v*v/FS,c-u*v/FS))
with open('offset.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['centihz','phase_index','plain','subtract_mean','intercept','plain_pass','mean_pass','intercept_pass'])
    for base in BASES:
        for off in OFFSETS:
            h=100*base+off
            for j in PHASES:
                x=[0.1+cos(2*pi*i*h/6400+pi*j/16) for i in range(FS)]
                y=transform(x+[0.]*(NFFT-FS))
                avg=fsum(x)/FS
                z=[y[k]-avg*ones[k] for k in range(NFFT//2)]
                choices=[max(bins,key=lambda i:projection(g[i],t[i])) for g,t in [(mat,y),(mat,z),(centered,z)]]
                w.writerow([h,j,*choices,*[int(passed(h,NFFT,k)) for k in choices]])
