"""Offline sensitivity analysis using public aggregate counts. Python 3.10+."""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import csv,sys
root=Path(__file__).resolve().parent
def table(name):
    with Path(name).open(newline='',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
rows=table(root/'by-repo.csv')
sizes={r['repository']:int(r['n']) for r in rows}
models=list(rows[0])[2:]
assert len(rows)==len(sizes)==12 and sum(sizes.values())==500 and len(models)==11
rates={m:{r['repository']:F(int(r[m]),int(r['n'])) for r in rows} for m in models}
assert all(0<=v<=1 for d in rates.values() for v in d.values())
def scores(w):
    if set(w)!=set(sizes) or min(w.values())<0 or sum(w.values())<=0:
        raise ValueError('Provide all twelve repository names with nonnegative weights and a positive total.')
    return {m:sum(w[r]*p for r,p in rates[m].items())/sum(w.values()) for m in models}
def gap(s):
    return (s['minimax-2-5-high']-s['gemini-3-flash-high'])*100
def pairs():
    a=scores(sizes)
    b=scores(dict.fromkeys(sizes,1))
    for x,y in combinations(models,2):
        u,v=a[x]-a[y],b[x]-b[y]
        yield [x,y,round(float(100*u),6),round(float(100*v),6),'reversal' if u*v<0 else 'tie involved' if u*v==0 else 'same direction']
def omissions():
    for r,n in sizes.items():
        w={k:int(k!=r) for k in sizes}
        a=scores({k:w[k]*sizes[k] for k in sizes})
        yield [r,n,round(float(gap(a)),6),round(float(gap(scores(w))),6),'|'.join(k for k in models if a[k]==max(a.values()))]
def export(name,head,data):
    with (root/name).open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(head.split())
        writer.writerows(data)
if __name__=='__main__':
    if len(sys.argv)>1:
        custom=table(sys.argv[1])
        if len(custom)!=len(sizes):raise ValueError('Expected twelve rows.')
        result=scores({r['repository']:F(r['weight']) for r in custom})
        for k in sorted(result,key=result.get,reverse=True):print(k,round(float(result[k]*100),4))
    else:
        p=list(pairs())
        o=list(omissions())
        assert len(p)==55 and sum(r[-1]=='reversal' for r in p)==6
        assert gap(scores(sizes))==0 and round(float(gap(scores(dict.fromkeys(sizes,1)))),2)==5.12
        assert round(next(r[3] for r in o if 'seaborn' in r[0]),2)==-3.51
        assert all(r[-1]=='claude-4-5-opus-high' for r in o)
        export('pairs.csv','first second issue_gap_pp repository_gap_pp direction',p)
        export('omissions.csv','omitted n_removed issue_gap_pp repository_gap_pp issue_leader',o)
        print('55 pairs, 6 strict reversals, 12 omissions. The issue-weighted leader survives every omission.')
