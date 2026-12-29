from math import log,exp
import csv
rows=list(csv.DictReader(open('budget.csv')))
assert len(rows)==5151
loss={}
for i in range(101):
    data=rows[i*51:i*51+51]
    # Equivalent survival: .99^N / (1-q)^(N-B)
    def detect(b,n):return 1-exp(n*log(.99)-(n-b)*log(1-i/10000))
    best=max(detect(b,360-6*b) for b in [1,51])
    for j,r in enumerate(data,1):
        n=int(r['runs'])
        assert n*10+j*60==3600 and n>=j and int(r['boots'])==j and int(r['boot_basis_points'])==i
        v=detect(j,n)
        assert abs(float(r['detection'])-v)<1e-11 and abs(float(r['regret'])-(best-v))<1e-11
        assert int(r['best'])==int(abs(best-v)<1e-11)
        loss[j]=max(loss.get(j,0),best-v)
for r in rows:assert int(r['robust'])==int(loss[int(r['boots'])]==min(loss.values()))
for r in csv.DictReader(open('sessions.csv')):
    b=int(r['boots'])
    assert abs((1-float(r['session_upper_95']))**b-.05)<1e-8
    for i,k in [(0,'iid_detect'),(50,'split_detect'),(100,'session_detect')]:assert abs(detect(b,300)-float(r[k]))<1e-9
print('All rows match independent log-space calculation.')
