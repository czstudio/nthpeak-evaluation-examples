"""Exact two-sided conditional label-swap test, Python 3.10+, no dependencies."""
from bisect import bisect_left, bisect_right
from collections import Counter
from math import comb, lcm
from pathlib import Path
import csv

def sums(strata):
    dist = Counter({0: 1})
    for m, weight in strata:
        new = Counter()
        for x, count in dist.items():
            for k in range(m + 1):
                new[x + (2*k - m)*weight] += count * comb(m,k)
        dist = new
    return dist

def test(rows, equal_repos):
    denominator = lcm(*(n for n,a,b in rows)) if equal_repos else 1
    weights = [denominator//n if equal_repos else 1 for n,a,b in rows]
    observed = sum((a-b)*w for (n,a,b),w in zip(rows,weights))
    strata = sorted([(a+b,w) for (n,a,b),w in zip(rows,weights) if a+b], reverse=True)
    cases = 2**sum(m for m,w in strata)
    left, right = sums(strata[::2]), sums(strata[1::2])
    keys = sorted(right)
    prefix = [0]
    for key in keys:
        prefix.append(prefix[-1] + right[key])
    assert sum(left.values()) * prefix[-1] == cases
    cut = abs(observed)
    extreme = cases if not cut else sum(count * (
        prefix[bisect_right(keys,-cut-x)] + prefix[-1] - prefix[bisect_left(keys,cut-x)]
    ) for x,count in left.items())
    scale = denominator*len(rows) if equal_repos else sum(n for n,a,b in rows)
    return (100*observed/scale,extreme,cases,extreme/cases)

def read():
    with Path(__file__).with_name('paired-counts.csv').open() as f:
        result = {}
        for row in csv.DictReader(f):
            n,a,b,t = map(int,(row[k] for k in ('n','minimax_only','gemini_only','same_verdict')))
            assert min(a,b,t)>=0 and a+b+t==n and n>0 and row['repository'] not in result
            result[row['repository']] = (n,a,b)
    assert len(result)==12 and sum(n for n,a,b in result.values())==500
    return result

if __name__=='__main__':
    import sys
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['excluded','weighting','gap_pp','extreme_assignments','assignments','two_sided_p'])
    data=read()
    for excluded in ['none',*data]:
        rows=[v for k,v in data.items() if k!=excluded]
        for equal in [False,True]:
            out.writerow([excluded,'repository' if equal else 'issue',*test(rows,equal)])
