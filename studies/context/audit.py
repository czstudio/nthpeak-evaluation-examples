"""Independent subset count from archived ranks and expected random tie breaks."""
import csv
from math import comb
from collections import Counter
from fractions import Fraction
rows=list(csv.DictReader(open('ranks.csv')))
masks=Counter()
for b in range(9):
    for mask in range(256):
        d=mask.bit_count()
        last=2+(mask & ((1<<b)-1)).bit_count()
        for k in range(last,11):
            masks[b,d,k]+=1
curves=list(csv.DictReader(open('curves.csv')))
assert len(curves)==729
with open('uniform.csv','w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['rule','kind','k','expected_pairs','percent'])
    for rule in ('all','title','weighted'):
        for kind in ('both','bridge','comparison'):
            sample=[x for x in rows if x['rule']==rule and kind in ('both',x['kind'])]
            n=len(sample)
            assert len({x['id'] for x in sample})==n
            counts=Counter(int(x['last'])-2 for x in sample)
            blocks=Counter((int(x['best_last']),int(x['worst_last']),int(x['gold_at_cut'])) for x in sample)
            for c in curves:
                if (c['rule'],c['kind'])!=(rule,kind):continue
                d,k=int(c['d']),int(c['k'])
                assert int(c['passes'])==sum(masks[b,d,k]*v for b,v in counts.items())
                assert int(c['total'])==n*comb(8,d)
            for k in range(2,11):
                # g gold entries share a tie block of size hi-lo+g beginning at rank lo-g+1.
                e=sum(v*Fraction(comb(max(0,min(k,hi)-lo+g),g),comb(hi-lo+g,g)) for (lo,hi,g),v in blocks.items())
                out.writerow([rule,kind,k,round(float(e),5),round(float(100*e/n),6)])
