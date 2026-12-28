"""Descriptive windows on the exact pooled gap. No pair-sampling assumptions."""
from analyze import emit,root,T
import csv
from fractions import Fraction as F
pairs=list(csv.DictReader((root/'pairs.csv').open()))
rows=[]
for p in ['0.1','0.25','0.5','1','2','3','100']:
 near=[r for r in pairs if 100*abs(int(r['gap']))<=F(p)*T]
 rows.append([p,len(near),sum(r['order']=='reversed' for r in near)])
emit('bands','max_pooled_gap_pp pairs reversals',rows)
print(rows)
