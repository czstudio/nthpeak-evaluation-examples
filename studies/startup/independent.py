"""Check both optima against a different floating-point solver. Optional SciPy."""
import csv
from fractions import Fraction
from pathlib import Path
from math import comb
from scipy.optimize import linprog
for row in csv.DictReader(Path(__file__).with_name('bounds.csv').open()):
    d,t=int(row['order']),int(row['threshold'])
    sign=1 if row['bound']=='low' else -1
    A=[[comb(k,i) for k in range(11)] for i in range(d+1)]
    b=[comb(10,i)*.08**i for i in range(d+1)]
    r=linprog([sign*(k>=t) for k in range(11)],A_eq=A,b_eq=b,options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    assert r.success and abs(sign*r.fun-float(Fraction(row['risk'])))<1e-8,(row,r.message)
print('200 LP optima match within 1e-8 absolute probability')
