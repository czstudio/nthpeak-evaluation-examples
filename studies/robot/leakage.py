"""Exact fixed-size simple random sample, with or without whole-vector grouping."""
from math import comb
from collections import Counter,defaultdict
from fractions import Fraction as F
import csv
rows=list(csv.DictReader(open('groups.csv')))
def choose(n,k):return comb(n,k) if 0<=k<=n else 0
def risk(groups,m):
 n=sum(groups);den=comb(n,m)
 clean=[1]+[0]*m
 for k in groups:
  for j in range(m,k-1,-1):clean[j]+=clean[j-k]
 e=sum(k*(F(m,n)-F(choose(n-k,m-k),den)) for k in groups)
 return e,F(clean[m],den)
with open('exposure.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('scope records heldout expected_exposed expected_fraction p_none'.split())
 for scope in ['all','1','2','3','4','5']:
  g=Counter(r['group'] for r in rows if scope=='all' or r['task']==scope)
  n=sum(g.values())
  for m in sorted({round(n*x/100) for x in [10,20,30,40,50]}):
   e,p=risk(list(g.values()),m)
   print(scope,n,m,round(float(e),3),float(e/m),float(p))
   w.writerow([scope,n,m,e,e/m,p])
