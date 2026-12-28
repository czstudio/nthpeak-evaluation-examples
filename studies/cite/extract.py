"""Reduce HotpotQA distractor dev v1 to paragraph lengths and supporting positions."""
import csv,json,sys
from collections import defaultdict
data=json.load(open(sys.argv[1],encoding='utf8'))
assert len(data)==len({r['_id'] for r in data})==7405
with open('positions.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['id','kind','n1','positions1','n2','positions2','valid'])
    for x in data:
        ctx=dict(x['context'])
        assert len(ctx)==len(x['context'])
        facts=defaultdict(list)
        for t,i in x['supporting_facts']: facts[t].append(i)
        assert len(facts)==2 and all(len(set(v))==len(v) for v in facts.values())
        valid=all(0<=i<len(ctx[t]) for t,v in facts.items() for i in v)
        row=[x['_id'],x['type']]
        for t in sorted(facts):
            row.extend([len(ctx[t]),' '.join(map(str,sorted(facts[t])))])
        w.writerow(row+[int(valid)])
