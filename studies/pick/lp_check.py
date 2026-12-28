"""Optional independent check using all eight flag strings, not grouped states."""
from itertools import product
import csv
from fractions import Fraction
from scipy.optimize import linprog
flags=list(product((0,1),repeat=3))
matrix=[[1]*8,*zip(*flags)]
n=0
for r in csv.DictReader(open('vertices.csv')):
    t=int(r['accuracy_pct'])/100
    j=int(r['good_files'])
    target=[1]+[t]*j+[1-t]*(3-j)
    values=[sum(x[:j])/sum(x) if sum(x) else j/3 for x in flags]
    for key,sign in [('low',1),('high',-1)]:
        fit=linprog([sign*v for v in values],A_eq=matrix,b_eq=target,method='highs')
        assert fit.success and abs(sign*fit.fun-float(Fraction(r[key])))<1e-9
        n+=1
print(n,'linear programs match the rational bounds')
