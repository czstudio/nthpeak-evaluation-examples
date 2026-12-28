print('branch_probability length mean_NLL geometric_mean')
from math import log,exp
for first in (.50,.05,.005):
    for n in (10,100,1000):
        mean = (-log(first)-(n-1)*log(.99))/n
        print(first,n,round(mean,5),round(exp(-mean),5))
