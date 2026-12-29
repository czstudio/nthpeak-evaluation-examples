"""Three-event retries with identical two-position counts."""
from itertools import permutations,product,combinations
from collections import Counter
import csv
keys='XYZ'
def credited(trace):
    total=0;previous=None
    for key in trace:
        if key!=previous:total+=1
        previous=key
    return total
def bad(trace):return credited(trace)!=len(set(trace))
def tables():
    for rows in product(list(permutations(keys)),repeat=3):
        if all(len(set(column))==3 for column in zip(*rows)):
            yield [a+b+rows[i][j] for i,a in enumerate(keys) for j,b in enumerate(keys)]
def main():
    triples=list(map(''.join,product(keys,repeat=3)))
    assert sum(map(bad,triples))==6
    groups=list(tables())
    assert len(groups)==12
    counts=Counter()
    with open('triples.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['panel','trace','correct_credits','actual_credits','detected'])
        for n,group in enumerate(groups,1):
            for i,j in combinations(range(3),2):
                assert Counter((t[i],t[j]) for t in group)==Counter(product(keys,repeat=2))
            counts[sum(map(bad,group))]+=1
            for t in group:w.writerow([n,t,len(set(t)),credited(t),int(bad(t))])
    print(sorted(counts.items()))
    with open('batch.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['draws','independent_uniform','fixed_random_panel','resampled_panel','distinct_uniform'])
        from math import comb
        from fractions import Fraction as F
        for n in range(1,28):
            iid=1-F(21,27)**n
            fixed=1-sum(v*F(9-k,9)**n for k,v in counts.items())/12
            resampled=1-(sum(v*F(9-k,9) for k,v in counts.items())/12)**n
            assert iid==resampled
            w.writerow([n,*[f'{float(p):.12f}' for p in (iid,fixed,resampled,1-F(comb(21,n),comb(27,n)))]])
if __name__=='__main__':main()
