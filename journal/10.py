print('cluster_size tail_percent sd_missing')
from math import comb
for size in (1,2,5,10,20,25,50,100):
    groups = 100//size
    tail = sum(comb(groups,i)*.08**i*.92**(groups-i)
               for i in range(groups+1) if size*i>=20)
    print(size,round(100*tail,5),round((7.36*size)**.5,2))
