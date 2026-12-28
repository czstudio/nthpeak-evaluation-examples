from math import log,ceil
for runs in (3,10,30,100):
    print(runs,'upper failure bound',round(1-.05**(1/runs),4))
print('runs for 1% bound',ceil(log(.05)/log(.99)))
