print('draws actual_percent balanced_percent')
from math import comb
from itertools import combinations
def coverage(sizes, k):
    n = sum(sizes)
    count = sum((-1)**j * comb(n-sum(group), k)
                for j in range(len(sizes)+1)
                for group in combinations(sizes,j))
    return count/comb(n,k)
sizes = [22,231,34,2,1,8,22,10,19,32,44,75]
for k in (12,50,100,250,476,477):
    print(k, format(100*coverage(sizes,k),'.9g'),
          format(100*coverage([42]*11+[38],k),'.9g'))
