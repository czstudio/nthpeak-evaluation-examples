"""Query any single-stage allocation. Example: python3 allocation.py 20 50"""
from analyze import P,detail,group
from statistics import mean
import random,sys
def score(m,k):
 if not (1<=m<=100 and 1<=k<=500):raise ValueError('1–100 candidates, 1–500 rows')
 rng=random.Random(20261229)
 rows=[]
 for _ in range(1 if k==500 else 200):
  ids=rng.sample(range(500),500)[:k]
  rows.append(detail(group([sum(p[i] for i in ids) for p in P]),m,k))
 return list(map(mean,zip(*rows)))
if __name__=='__main__':
 m,k=map(int,sys.argv[1:])
 print('candidates,rows,cost,validation,check,writers,perfect,top_count,tied')
 print(m,k,m*k,*score(m,k),sep=',')
