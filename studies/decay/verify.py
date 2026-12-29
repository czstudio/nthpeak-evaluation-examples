import csv,math
from fractions import Fraction as F
rows=list(csv.reader(open('intervals.csv',encoding='utf-8',newline='')))[1:]
assert len(rows)==7
for step,lo,hi,width,a,b in rows:
    h=F(step)/2
    # For integer seconds t, ratio^t = 2^360. Test without logs.
    low=(80-h)/(20+h);high=(80+h)/(20-h)
    assert low**int(b)<2**360<=low**(int(b)+1)
    assert high**(int(a)-1)<=2**360<high**int(a)
    x,y=[60*(6/math.log2(float(r))) for r in (high,low)]
    assert max(abs(u-float(v)) for u,v in zip([x,y,y-x],[lo,hi,width]))<0.000000501
