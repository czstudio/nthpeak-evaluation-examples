"""Join questions transitively on exact annotated titles, before discarding text."""
import csv,json,sys
from collections import defaultdict
data=json.load(open(sys.argv[1],encoding='utf8'))
titles=defaultdict(list)
for x in data:
    ctx=dict(x['context'])
    if not all(0<=i<len(ctx[t]) for t,i in x['supporting_facts']):continue
    for t in set(t for t,_ in x['supporting_facts']):titles[t].append(x['_id'])
parent={}
def root(i):
    parent.setdefault(i,i)
    while parent[i]!=i:
        parent[i]=parent[parent[i]]
        i=parent[i]
    return i
for ids in titles.values():
    for uid in ids:
        a,b=root(ids[0]),root(uid)
        parent[max(a,b)]=min(a,b)
with open('clusters.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['id','component'])
    w.writerows((uid,root(uid)) for uid in sorted(parent))
