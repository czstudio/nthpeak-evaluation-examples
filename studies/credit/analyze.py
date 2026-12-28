"""Exact conditional contrasts, using the archived Django panel. Python 3.10+."""
import csv, itertools, math, collections
from pathlib import Path
root=Path(__file__).resolve().parent
def rows(name):
    with (root.parent/'django'/name).open() as f:
        return list(csv.DictReader(f))
panel=rows('suite.csv')[2:-2]
ids=[x['revision'] for x in panel]
gold={x['revision'] for x in panel if int(x['extended_module_ok'])}
assert len(ids)==len(set(ids))==11 and len(gold)==6
observations=collections.defaultdict(set)
for r in rows('orm.csv'):
    if r['revision'] in ids and r['pass']=='0':
        observations[r['inner_query'],r['placement']].add(r['revision'])
probes=sorted({(r['inner_query'],r['placement']) for r in rows('orm.csv')})
assert len(probes)==16
pairs=list(itertools.combinations(probes,2))
def score(rejected,k):
    assert not rejected & gold
    counts=collections.Counter()
    for g in itertools.combinations(ids,k):
        fail=rejected.intersection(g)
        passed=set(g)-fail
        tie=passed-gold
        counts['groups']+=1
        if not fail or not passed:continue
        counts['mixed']+=1
        counts['leak']+=bool(tie)
        counts['all_bad']+=not passed&gold
        counts['wrong_share']+=len(tie)/len(passed)
    return counts
if __name__=='__main__':
    for family in [list(itertools.combinations(probes,n)) for n in [1,2,3,4]]:
        hist=collections.Counter()
        for tests in family:
            rejected=set().union(*(observations[t] for t in tests))
            hist[len(rejected)]+=1
        print(len(family[0]),sorted(hist.items()))
    for k in [2,4,6,8,10,11]:
        for d in range(6):
            c=score(set(sorted(set(ids)-gold)[:d]),k)
            print(k,d,c['groups'],c['mixed'],c['leak'],c['all_bad'],round(c['wrong_share']/(c['mixed'] or 1),6))
    for x in probes:print(*x,len(observations[x]))
