"""An entire receipt pair may share a mistake. Collapse to independent edit positions, not statistical independence."""
import csv,itertools
from collections import defaultdict
from math import comb
with open('families.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['grid','rule','different_rows','different_families','miss_chance_12'])
 for p in ('','wide-'):
  data=list(csv.reader(open(p+'cases.csv')))
  names=data[0][4:];rows=data[1:]
  for i,name in enumerate(names[1:],1):
    affected=[r for r in rows if r[4]!=r[4+i]]
    m=len(affected);g=len({(r[1],r[2]) for r in affected})
    w.writerow([p.rstrip('-') or 'narrow',name,m,g,comb(len(rows)-m,12)/comb(len(rows),12)])
    if name in ['ask_before_amount','missing_include','missing_hold']:assert m==4 and g==2
  # Demonstrate a genuine ambiguity even when every row is available.
  # Swap one whole family from each of two rules differing in exactly two families.
  differing={r[1] for r in rows if r[4]!=r[4+8]}
  assert differing=={'50001','62000'}
  mixed=[r[4] if r[1]=='50001' else r[4+8] for r in rows]
  for j in (4,4+8):
    assert len({(r[1],r[2]) for r,x in zip(rows,mixed) if r[j]!=x})==1
