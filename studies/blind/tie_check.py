"""Post-selection tie rule check and validation scene overlaps."""
from check import rows,root,read
import csv
from fractions import Fraction as F
from collections import Counter
with (root/'ties.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('panel tied_rows first last uniform_expectation'.split())
 for name in ['unique','balanced_low','balanced_high']:
  ids=[q for pair in read(name) for q in pair.values()]
  tied=first=last=0;avg=F(0)
  for q in ids:
   r=rows[q];m=r['modes'].split();a=r['answer']
   assert m[0]==r['guess']
   tied+=len(m)>1;first+=a==m[0];last+=a==m[-1];avg+=F(int(a in m),len(m))
  w.writerow([name,tied,first,last,float(avg)])
  if name=='balanced_low':low=set(ids)
  if name=='balanced_high':
   print('Shared questions',len(low.intersection(ids)))
   print('Shared scenes',len({rows[i]['scene'] for i in low}&{rows[i]['scene'] for i in ids}))
   for r in [low,set(ids)]:
    print('Example',sorted(i for i in r if rows[i]['wording']==rows['47622']['wording']))
