import csv
from collections import Counter
from math import comb
rows=list(csv.DictReader(open('ranks.csv')))
def write(name,header,records):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(records)
curves=[]
hist=[]
ties=[]
for rule in ('all','title','weighted'):
    for kind in ('both','bridge','comparison'):
        part=[x for x in rows if x['rule']==rule and kind in ('both',x['kind'])]
        n=len(part)
        counts=Counter(int(x['last'])-2 for x in part)
        hist.append([rule,kind,n,*[counts[b] for b in range(9)]])
        for k in range(2,11):
            ties.append([rule,kind,k,n,*[sum(int(x[key])<=k for x in part) for key in ('last','reverse_last','best_last','worst_last')],sum(int(x[key])<=k for x in part for key in ('first','last'))])
            for d in range(9):
                passes=sum(c*sum(comb(b,j)*comb(8-b,d-j) for j in range(min(d,k-2)+1)) for b,c in counts.items())
                total=n*comb(8,d)
                curves.append([rule,kind,k,d,passes,total,round(100*passes/total,6)])
write('curves','rule kind k d passes total percent',curves)
write('histogram','rule kind n b0 b1 b2 b3 b4 b5 b6 b7 b8',hist)
write('ties','rule kind k n forward reverse best worst hits',ties)
pairs=[]
for k in range(2,10):
    for kind in ('both','bridge','comparison'):
        cells=Counter()
        for t,a,w in zip(rows[::3],rows[1::3],rows[2::3]):
            assert a['id']==w['id']==t['id']
            if kind in ('both',a['kind']): cells[int(a['last'])<=k,int(w['last'])<=k]+=1
        pairs.append([k,kind,cells[1,1],cells[0,1],cells[1,0],cells[0,0]])
write('paired','k kind both weighted_only title_only neither',pairs)
