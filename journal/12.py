print('incoming acceptance AOQ ATI')
from math import comb
N,n,c = 10000,52,3
for p in (.01,.03,.05,.06,.10):
    accept = sum(comb(n,i)*p**i*(1-p)**(n-i)
                 for i in range(c+1))
    aoq = accept*p*(N-n)/N
    ati = n+(1-accept)*(N-n)
    print(p,round(accept,6),round(aoq,6),round(ati,1))
