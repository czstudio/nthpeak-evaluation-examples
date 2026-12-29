from collections import Counter
from math import factorial
import csv
rows=list(csv.reader(open('clearance.csv',encoding='utf-8',newline='')))[1:]
assert [int(row[0]) for row in rows]==list(range(150,451,50))
for row in rows:
    t,a,b,clean,total,*hist=map(int,row)
    dp=Counter({(0,0):1})
    for i in range(9):
        nxt=Counter()
        for (mask,n),v in dp.items():
            for j in range(9):
                if not mask>>j&1:
                    nxt[mask|1<<j,n+(300+50*i-25*j<t)]+=v
        dp=nxt
    assert hist==[dp[511,k] for k in range(10)]
    assert (a,b,clean,total)==(min(k for m,k in dp),max(k for m,k in dp),hist[0],factorial(9))
    assert sum(k*v for k,v in enumerate(hist))==factorial(8)*sum(300+50*i-25*j<t for i in range(9) for j in range(9))
