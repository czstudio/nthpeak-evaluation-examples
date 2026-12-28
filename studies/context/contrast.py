"""Which reversals persist under every possible tie break?"""
import csv
from collections import Counter
rows=list(csv.DictReader(open('ranks.csv')))
with open('contrast.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['k','kind','fixed_both','fixed_weighted_only','fixed_title_only','fixed_neither','ambiguous','ambiguous_net_weighted'])
    for k in range(2,11):
        for kind in ('both','bridge','comparison'):
            count=Counter()
            for t,a in zip(rows[1::3],rows[2::3]):
                assert t['rule']=='title' and a['rule']=='weighted' and t['id']==a['id']
                if kind not in ('both',t['kind']):continue
                if any(int(r['best_last'])<=k<int(r['worst_last']) for r in (t,a)):
                    count['ambiguous']+=1
                    count['net']+=(int(a['last'])<=k)-(int(t['last'])<=k)
                else:count[int(t['last'])<=k,int(a['last'])<=k]+=1
            w.writerow([k,kind,count[1,1],count[0,1],count[1,0],count[0,0],count['ambiguous'],count['net']])
