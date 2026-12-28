"""Run with the HotpotQA distractor dev JSON as the sole argument."""
import csv, json, re, sys
from collections import Counter
def tokens(s):
    return set(re.findall('[a-z0-9]+',s.lower()))
items=json.load(open(sys.argv[1]))
assert len(items)==7405
with open('ranks.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['id','kind','rule','first','last','best_last','worst_last','reverse_last','gold_at_cut'])
    for x in items:
        docs=x['context']
        gold={a for a,i in x['supporting_facts']}
        assert len(gold)==2 and gold<={a for a,_ in docs} and len(set(a for a,_ in docs))==len(docs)
        if len(docs)!=10: continue
        q=tokens(x['question'])
        for rule in ('all','title','weighted'):
            scores=[]
            for title,sent in docs:
                t=len(q & tokens(title))
                a=len(q & tokens(title+' '+' '.join(sent)))
                scores.append({'all':a,'title':t,'weighted':a+2*t}[rule])
            gs=[i for i,(a,_) in enumerate(docs) if a in gold]
            def ranks(sign):
                order=sorted(range(10),key=lambda i:(-scores[i],sign*i))
                return sorted(order.index(i)+1 for i in gs)
            low=min(scores[i] for i in gs)
            bounds=[2+sum(s>low or (tie and s==low) for i,s in enumerate(scores) if i not in gs) for tie in (False,True)]
            w.writerow([x['_id'],x['type'],rule,*ranks(1),*bounds,ranks(-1)[1],sum(scores[i]==low for i in gs)])
