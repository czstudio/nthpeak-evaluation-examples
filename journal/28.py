print('threshold single independent_50 union_bound')
from math import comb
for cutoff in range(15,21):
    q = sum(comb(20,i) for i in range(cutoff,21))/2**20
    print(cutoff,round(q,6),round(1-(1-q)**50,6),
          round(min(1,50*q),6))
