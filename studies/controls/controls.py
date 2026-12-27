"""Arithmetic exhibits for the reward and environment essays. No training jobs."""
from math import isclose
def mixed(p,k): return 1-p**k-(1-p)**k
def reward(p,k,fp):
    # Perfect sensitivity, independent false positives conditional on a wrong answer.
    accepted=p+(1-p)*fp
    signal=mixed(accepted,k)
    fake=(1-p)**k*mixed(fp,k)
    return mixed(p,k),signal,fake/signal
for p in [0,.01,.05,.5,.95,.99,1]:
    print(p,'true mixed',mixed(p,8))
for p in [.01,.05,.5]:
    print(p,'true mixed, observed mixed, all-wrong share of observed mixed',reward(p,8,.02))
for k in (2,8,32,128):
    print(k,'any mistaken acceptance, all wrong',1-.98**k)
for uses in (4,6,8,12):
    own=12000+(1200+.08*5000)*uses
    rent=3000*uses
    print(uses,own,rent)
from itertools import product
traces=list(product('XYZ',repeat=3))
def exposes(t):return t[0]==t[2]!=t[1]
assert sum(map(exposes,traces))==6
assert not any(exposes(t) for t in traces if t[0]==t[1] or t[1]==t[2])
for n in (1,4,10,11,12): print(n,'uniform detection',1-(21/27)**n)
assert (21/27)**12<.05<(21/27)**11
assert isclose(reward(.01,8,.02)[2],.6406,abs_tol=.0001)
print('shared false acceptance shock',.98*mixed(.01,8))
