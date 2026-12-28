"""Prove minimum panel sizes by small integer certificates. No optimizer needed."""
from itertools import combinations,product
from collections import Counter
import csv,math
plans={
 ('narrow','screen'):[[20,40,48],[20,21,49,60,61,69],[1,20,21,39,41,49,60,61,68,69],[0,1,20,21,38,39,40,41,48,49,60,61,68,69]],
 ('wide','screen'):[[32,64,78],[32,33,79,96,97,111],[1,32,33,63,65,79,96,97,110,111],[0,1,32,33,62,63,64,65,78,79,96,97,110,111]],
 ('wide','identify'):[[0,46,64,70,77,78],[0,1,62,63,64,91,96,108,110,114,123],[0,1,31,33,62,63,64,71,79,85,96,97,102,103,111,115,117],[0,1,30,31,32,33,62,63,64,65,71,79,84,91,96,97,103,111,112,114,116,123]]
}
def dist(a,b):return sum(u!=v for u,v in zip(a,b))
def neighbors(s):
 yield s
 for i,c in enumerate(s):
    for v in 'IAH':
        if v!=c:yield s[:i]+v+s[i+1:]
with open('panels.csv','w',newline='') as out,open('signatures.csv','w',newline='') as sig:
 w=csv.writer(out);w.writerow(['grid','goal','distance','minimum','ids','responses_checked_at_distance_3'])
 sw=csv.writer(sig);sw.writerow(['grid','goal','distance','rule','signature'])
 for (grid,goal),panels in plans.items():
    data=list(csv.reader(open(('wide-' if grid=='wide' else '')+'cases.csv')))
    names=data[0][4:];V=[r[4:] for r in data[1:]]
    pairs=[(a,b) for a,b in combinations(range(11),2) if a==0 or goal=='identify']
    assert min(sum(r[a]!=r[b] for r in V) for a,b in pairs)==4
    for d,ids in enumerate(panels,1):
        assert len(ids)==len(set(ids))
        strings=[''.join(V[i][j] for i in ids) for j in range(11)]
        assert min(dist(strings[i],strings[j]) for i,j in pairs)==d
        if goal=='screen':
            # Four rule comparisons need d hits each. Only two rows can double-count.
            hits=[sum(r[0]!=r[j] for j in (1,4,8,9)) for r in V]
            assert max(hits)==2 and hits.count(2)==2
            assert max(sum(r[0]!=r[j] for j in (4,8,9)) for r in V)==1
            lb=max(3*d,4*d-2)
        else:
            # Weight four comparisons with disjoint witness sets by two and the three edges of a triangle by one.
            weights={(0,1):2,(0,7):2,(1,2):2,(5,10):2,(0,4):1,(0,5):1,(4,5):1}
            assert all(p in pairs for p in weights)
            assert max(sum(v*(r[i]!=r[j]) for (i,j),v in weights.items()) for r in V)==2
            lb=math.ceil(sum(weights.values())*d/2)
        assert lb==len(ids)
        tested=0
        if d==3:
            for j,s in enumerate(strings):
                for y in neighbors(s):
                    if goal=='screen':assert (dist(y,strings[0])<=1)==(j==0)
                    else:assert [k for k,t in enumerate(strings) if dist(y,t)<=1]==[j]
                    tested+=1
        for name,s in zip(names,strings):sw.writerow([grid,goal,d,name,s])
        w.writerow([grid,goal,d,lb,' '.join(map(str,ids)),tested])
print('Lower bounds equal witnesses. All single substitutions checked.')
