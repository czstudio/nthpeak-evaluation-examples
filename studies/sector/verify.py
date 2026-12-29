from itertools import product
import csv
rows=list(csv.reader(open('rules.csv',encoding='utf-8',newline='')))[1:]
assert len(rows)==16 and list(map(int,rows[0][2:]))==[24,6,12,48]
# A,C expose both entries of both binary maps. B,D recombine their outputs.
decode={24:('R',60),6:('D',60),12:('D',120),48:('R',120)}
assert len({(r[2],r[4]) for r in rows})==16
for _,_,*r in rows:
    a,b,c,d=[decode[int(x)] for x in r]
    assert b==(c[0],a[1]) and d==(a[0],c[1])
tests=list(csv.reader(open('probes.csv',encoding='utf-8',newline='')))[1:]
assert len(set(x[0] for x in tests))==15
for cards,n,m,h in tests:
    edges=[decode[[24,6,12,48]['ABCD'.index(c)]] for c in cards]
    vertices=set(sum(([x,y] for x,y in edges),[]))
    patterns={tuple(x in s and y in s for x,y in edges) for bits in product([0,1],repeat=4)
              for s in [{i for i,j in zip(['R','D',60,120],bits) if j}]}
    assert (int(n),int(m),int(h))==(2**len(vertices),len(patterns),2**(4-len(vertices)))
