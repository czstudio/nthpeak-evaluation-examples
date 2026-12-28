"""Sensitivity to status miscoding. Tests remain fixed throughout."""
import csv
from fractions import Fraction as F
from collections import Counter
def threshold(o,u,b,c,swap):
    for k in range(min(u,b)+1):
        # Reclassify k failed omissions as open. Optionally trade k passing open items back.
        if F(u-k,u+c-k+swap*k)<=F(o+k,o+b+k-swap*k):
            return k
with open('tables.csv') as f:
    rows=list(csv.reader(f))[1:]
for swap in [True,False]:
    hist=Counter(threshold(o,u,b,c,swap) for _,o,u,_,b,c in (map(int,r[:6]) for r in rows))
    print('matched pairs' if swap else 'one-way moves',sorted(hist.items()))
def setup(o,u,b,c,cost):
    return next(k for k in range(min(u,b)+1) if (100-cost)*F(u-k,u+c)<=100*F(o+k,o+b))
for cost in [0,10,13,15,17]:
    thresholds=[setup(o,u,b,c,cost) for _,o,u,_,b,c in (map(int,r[:6]) for r in rows)]
    print('setup',cost,min(thresholds),max(thresholds))
