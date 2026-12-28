"""Independent combinatorial check of the empirical two-probe experiment."""
from analyze import *
from fractions import Fraction as F
C=math.comb
for k in range(2,12):
    hist=collections.Counter()
    for a,b in pairs:
        # Read the original rows, without using analyze.observations for the labels.
        reject={r['revision'] for r in rows('orm.csv') if r['revision'] in ids and
                (r['inner_query'],r['placement']) in (a,b) and r['pass']=='0'}
        d=len(reject)
        hist[d]+=1
        c=score(reject,k)
        mix=C(11,k)-C(11-d,k)-C(d,k)
        leak=C(11,k)-C(11-d,k)-C(6+d,k)+C(6,k)
        bad=C(5,k)-C(5-d,k)-C(d,k)
        assert (mix,leak,bad)==(c['mixed'],c['leak'],c['all_bad'])
        assert abs(c['wrong_share']-mix*F(5-d,11-d))<1e-8
    assert hist=={0:45,3:21,5:54}
# Exact with-replacement sensitivity, all ordered draws equiprobable.
for k in (2,4,8):
    for d in (3,5):
        m=11**k-(11-d)**k-d**k
        l=11**k-(11-d)**k-(6+d)**k+6**k
        print(k,d,round(m/11**k,6),round(l/m,6))
print('1200 panel checks passed')
weak=observations['none','column']
strong=weak|observations['none','together']
assert weak=={r['revision'] for r in panel if r['next_django_test']!='ok'}
assert strong==set(ids)-gold
for scenario in [None]+sorted(gold):
    ref=gold-{scenario}
    for reject in (weak,strong):
        shares=[]
        for group in itertools.combinations(ids,8):
            passed=set(group)-reject
            if 0<len(passed)<8:
                shares.append(F(len(passed-ref),len(passed)))
        print(scenario,len(reject),len(shares),sum(x>0 for x in shares),sum(shares)/len(shares))
