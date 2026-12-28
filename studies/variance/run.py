"""Regenerate a deterministic translation and permutation stress test. Python 3.10+."""
from itertools import permutations
from math import fsum, sqrt, isfinite
from collections import Counter
from csv import writer
from sys import float_info

BASE = (0, 1, 2, 4, 8)
OFFSETS = [0] + [2**i for i in range(57)]
METHODS = ('raw', 'two_pass', 'online', 'shift_float', 'shift_int')
TOL = 0.001

def exact_var(x):
    # Inputs here are integers, including when recovered from rounded floats.
    n = len(x)
    return (n * sum(v*v for v in x) - sum(x)**2) / (n*n)

def centered(x):
    mean = fsum(x) / len(x)
    return fsum((v-mean)*(v-mean) for v in x) / len(x)

def evaluate(original):
    x = list(map(float, original))
    n = len(x)
    mean = fsum(x) / n
    raw = fsum(v*v for v in x) / n - mean*mean
    m = ss = 0.
    for i, v in enumerate(x, 1):
        delta = v-m
        m += delta/i
        ss += delta*(v-m)
    return raw, centered(x), ss/n, centered([v-x[0] for v in x]), centered([float(v-original[0]) for v in original])

def grade(v, target):
    if not isfinite(v) or v < 0: return 'invalid'
    return 'pass' if abs(sqrt(v)-sqrt(target)) <= TOL else 'miss'

def main():
    assert (float_info.radix, float_info.mant_dig, float_info.rounds) == (2,53,1)
    with open('summary.csv','w',newline='') as f, open('cases.csv','w',newline='') as g:
        tab, detail = writer(f), writer(g)
        tab.writerow(['offset','distinct','stored_variance','method','pass_original','pass_stored','invalid','unique_outputs','min_variance','max_variance'])
        detail.writerow(['offset','order',*METHODS])
        for c in OFFSETS:
            z = [c+i for i in BASE]
            stored = [int(float(i)) for i in z]
            a,b = exact_var(z), exact_var(stored)
            assert a == 8
            runs = []
            for p in permutations(BASE):
                v = evaluate([c+i for i in p])
                runs.append(v)
                detail.writerow([c,' '.join(map(str,p)),*v])
            for method,vals in zip(METHODS,zip(*runs)):
                scores = Counter(grade(v,a) for v in vals)
                tab.writerow([c,len(set(stored)),b,method,scores['pass'],sum(grade(v,b)=='pass' for v in vals),scores['invalid'],len(set(vals)),min(vals),max(vals)])
if __name__ == '__main__': main()
