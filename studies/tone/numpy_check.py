"""Optional independent NumPy check. Regenerate each time series directly."""
import numpy as np
from score import load
table=load()
worst=1.0
for (s,h,j,m,n),k in table.items():
    i=np.arange(s*64)
    theta=2*np.pi*(h/100)*i/64+j*np.pi/16
    x=np.exp(1j*theta) if m=='complex' else np.cos(theta)
    if m=='hann':x*=np.hanning(len(i)+1)[:-1]
    y=np.abs(np.fft.fft(x,n=n)[1:n//2])
    assert np.argmax(y)+1==k,(s,h,j,m,n,k)
    worst=min(worst,float((y.max()-np.partition(y,-2)[-2])/y.max()))
print(np.__version__,len(table),'bins matched, smallest relative lead',worst)
import csv
theta=np.arange(1,4096)[:,None]*np.arange(64)[None,:]*(2*np.pi/8192)
basis=np.stack([np.cos(theta),np.sin(theta)],axis=2)
q,_=np.linalg.qr(basis)
with open('fit.csv') as f:
    rows=list(csv.DictReader(f))
data=np.array([np.cos(2*np.pi*int(r['centihz'])/6400*np.arange(64)+int(r['phase_index'])*np.pi/16) for r in rows])
for i in range(0,len(rows),32):
    coeff=np.einsum('ftc,rt->rfc',q,data[i:i+32],optimize=True)
    best=np.argmax((coeff**2).sum(axis=2),axis=1)+1
    assert list(best)==[int(r['fit']) for r in rows[i:i+32]]
print(len(rows),'least-squares bins matched by QR')
with open('offset.csv') as f:
    more=list(csv.DictReader(f))
assert [(r['centihz'],r['phase_index']) for r in rows]==[(r['centihz'],r['phase_index']) for r in more]
qc,_=np.linalg.qr(basis-basis.mean(axis=1,keepdims=True))
x=data+0.1
for name,a,b in [('plain',x,q),('subtract_mean',x-x.mean(axis=1,keepdims=True),q),('intercept',x-x.mean(axis=1,keepdims=True),qc)]:
    for i in range(0,len(more),32):
        coeff=np.einsum('ftc,rt->rfc',b,a[i:i+32],optimize=True)
        best=np.argmax((coeff**2).sum(axis=2),axis=1)+1
        assert list(best)==[int(r[name]) for r in more[i:i+32]]
    print(name,len(more),'bins matched')
with open('continuous.csv') as f:
    refined=list(csv.DictReader(f))
assert len(refined)==len(rows) and [(r['centihz'],r['phase_index']) for r in refined]==[(r['centihz'],r['phase_index']) for r in rows]
for i in range(0,len(rows),16):
    y=np.abs(np.fft.rfft(data[i:i+16],n=65536,axis=1)[:,1:-1])
    fine=(np.argmax(y,axis=1)+1)/1024
    assert np.all(abs(fine-np.array([float(r['refined_hz']) for r in refined[i:i+16]]))<0.00050)
print('All 480 local peaks within 0.00050 Hz of the 65,536-point grid winners')
