"""Analytical example. Fixed 8% outage risk per independent dependency."""
from fractions import Fraction
from math import comb
import csv,sys
p=Fraction(2,25)
def losses(group_size):
    n=100//group_size
    assert n*group_size==100
    mass={k*group_size:comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)}
    assert sum(mass.values())==1 and sum(k*q for k,q in mass.items())==8
    return mass

out=csv.writer(sys.stdout)
out.writerow(['tasks_per_dependency','dependencies','loss_threshold','probability_at_least_threshold','probability_perfect_run'])
for group in [1,2,4,5,10,20,25,50,100]:
    mass=losses(group)
    for threshold in [1,5,10,11,20,30,50,100]:
        risk=sum(v for k,v in mass.items() if k>=threshold)
        out.writerow([group,100//group,threshold,float(risk),float(mass[0])])
