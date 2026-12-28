print('Exact two-sided test on discordant pairs')
from math import comb
for lost,gained in [(3,1),(30,10)]:
    n = lost + gained
    p = min(1,2*sum(comb(n,i) for i in
               range(min(lost,gained)+1))/2**n)
    print('discordant',n,'two-sided p',round(p,6))
