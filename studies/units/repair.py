"""Exact decimal input on a declared 1 pA grid. Offline exercise for bounded finite tokens."""
import csv,math
from decimal import Decimal as D
from fractions import Fraction as F
from collections import Counter

def ticks(token,unit):
    v=F(D(token))*{'nA':10**3,'uA':10**6,'A':10**12}[unit]
    if v.denominator!=1:
        raise ValueError('off grid')
    return v.numerator

def grade(r,x):
    return 100*abs(x-r)<=max(200000,abs(r))

def serialize(x,exponent):
    return str(D(x).scaleb(exponent))
counts=Counter()
rows=list(csv.DictReader(open('boundaries.csv')))
with open('agreement.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['unit_pattern_nA_uA_A','edge_rows','first_ref_nA','first_output_nA'])
 first={}
 for a in rows:
    pattern=''
    for k,e in [('nA',0),('uA',-3),('A',-9)]:
        s,t=[serialize(a[x],e) for x in ['ref_nA','out_nA']]
        pred=grade(ticks(s,k),ticks(t,k))
        assert pred==(a['exact'][0]=='1')==(D(a['offset_nA'])<=0)
        pattern+=a[k][0]
    if a['offset_nA']=='0':
        counts[pattern]+=1
        first.setdefault(pattern,(a['ref_nA'],a['out_nA']))
 for k in sorted(counts):w.writerow([k,counts[k],*first[k]])
assert len(rows)==6006 and counts['000']==180 and counts['111']==271
assert F(8e-9)-F(6e-9)==F(8e-9-6e-9)>F(2e-9)
assert math.nextafter(2e-9, math.inf)==8e-9-6e-9
try:ticks('0.0005','nA')
except ValueError:pass
else:raise AssertionError
print('18,018 decimal-parse checks passed. The subtraction in the lead example is exact on stored operands.')
