"""Independent check using rule signatures and inclusion-exclusion on the ten faulty rules."""
from itertools import combinations
from math import comb
import csv
for p in ['', 'wide-']:
 table=list(csv.reader(open(p+'cases.csv')))[1:]
 vectors=[tuple(row[4:]) for row in table]
 assert len(vectors)==(128 if p else 80)
 # For a subset of mistaken policies, count panels on which they all escape detection.
 missed=[sum(all(row[0]==row[j+1] for j in range(10) if m>>j&1) for row in vectors) for m in range(1024)]
 for line in list(csv.reader(open(p+'power.csv')))[1:]:
    k,total,all_found,contract=map(int,line[:4])
    assert sum((-1)**bin(m).count('1')*comb(x,k) for m,x in enumerate(missed))==contract
    assert total==comb(len(vectors),k)
    if not p:assert all_found==0
 def signatures(panel):return list(zip(*panel))
 assert len(set(signatures(vectors)))==(11 if p else 10)
 # Equivalent partitions are interchangeable when looking only for the smallest witness.
 options={}
 for i,v in enumerate(vectors):
    partition=tuple(v.index(letter) for letter in v)
    options.setdefault(partition,i)
 for target in ['correct','all']:
    if not p and target=='all':continue
    for k in range(1,7):
        best=None
        for ids in combinations(options.values(),k):
            sig=signatures([vectors[i] for i in ids])
            if (sig[0] not in sig[1:] if target=='correct' else len(set(sig))==11):
                best=ids;break
        if best:break
    assert best and k==(3 if target=='correct' else 6)
    print(p or 'original',target,k,best)
print('All inclusion-exclusion checks and minimum panel sizes passed.')
