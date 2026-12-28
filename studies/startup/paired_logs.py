"""Two synthetic logs. Row order is for inspection, not a time process."""
from itertools import combinations
from collections import Counter
from pathlib import Path
from fractions import Fraction as F
import csv
root=Path(__file__).parent
images=range(10)
with (root/'nights.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['scenario','row',*[f'down_{i}' for i in images],'missing_tasks'])
    for name,counts in [('A',{0:161,1:46,10:4}),('B',{0:305,1:14,2:4})]:
        logs=[]
        for size,n in counts.items():
            for group in combinations(images,size):
                logs.extend([tuple(int(i in group) for i in images)]*n)
        assert len(logs)==625
        for j,row in enumerate(logs):out.writerow([name,j+1,*row,10*sum(row)])
        for i,j in combinations(images,2):
            assert Counter((r[i],r[j]) for r in logs)=={(0,0):529,(1,0):46,(0,1):46,(1,1):4}
        hist=Counter(map(sum,logs))
        assert hist==({0:161,1:460,10:4} if name=='A' else {0:305,1:140,2:180})
        assert sum((10*sum(row)-8)**2 for row in logs)==625*736//10
        assert sum(10*sum(row) for row in logs)==5000
        print(name,hist)
with (root/'bounds.csv').open() as f:
    rows=list(csv.reader(f))[1:]
    assert len(rows)==200
    for d,t,side,risk,iid,*weights in rows:
        w=list(map(F,weights))
        assert min(w)>=0 and sum(w)==1 and sum(w[int(t):])==F(risk)
        assert (F(risk)<=F(iid) if side=='low' else F(risk)>=F(iid))
        if (d,t)==('2','2'):assert F(risk)==(F(4,625) if side=='low' else F(180,625))
