"""Exact synthetic example. Run with Python 3.10+ in this directory."""
import csv
from itertools import combinations, product
from collections import Counter
from math import comb
from pathlib import Path
root=Path(__file__).parent

def emit(name,columns,rows):
    with (root/name).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)

def histogram(n,d):
    # Given the d failed tasks in the joint update, track how many
    # have survived every other build. Each other failure set is size d.
    h={d:1}
    for _ in range(3):
        out=Counter()
        for k,weight in h.items():
            for loss in range(min(k,d)+1):
                out[k-loss]+=weight*comb(k,loss)*comb(n-k,d-loss)
        h=out
    assert sum(h.values())==comb(n,d)**3
    return h

def main():
    n,d=12,2
    cells='old image_only grader_only both'.split()
    cases={'shared':[{0,1}]*4,'separate':[{0,1},{2,3},{4,5},{6,7}],
           'partial':[{0,1},{0,2},{1,2},{2,3}]}
    rows=[]
    for label,sets in cases.items():
        for i in range(n):
            a,b,c,e=[int(i not in f) for f in sets]
            rows.append((label,i+1,a,b,c,e,e-b-c+a,int((a,b,c,e)==(1,1,1,0))))
    emit('replays.csv','design task old image_only grader_only both contrast joint_only_failure',rows)
    for label,k in zip(cases,[0,2,1]):
        r=[x for x in rows if x[0]==label]
        assert [sum(x[i] for x in r) for i in range(2,8)]==[10,10,10,10,0,k]
    hist=histogram(n,d)
    emit('alignments.csv','joint_only_failures assignments_fixed_joint assignments_all',[(k,hist[k],hist[k]*comb(n,d)) for k in sorted(hist)])
    grid=[]
    for size in (8,12,24,48):
        for failures in range(1,size):
            h=histogram(size,failures)
            ratios=[k for k in h if h[k]]
            assert min(ratios)==0
            assert max(ratios)==min(failures,size-failures)
            grid.append((size,failures,min(ratios),max(ratios)))
    emit('bounds.csv','tasks failures_per_cell lower upper',grid)
    print(hist)
if __name__=='__main__':main()
