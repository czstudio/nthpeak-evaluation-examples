"""Post hoc controls suggested during static review. Run after run.py."""
from math import sqrt
from run import BASE, evaluate, permutations, exact_var
from itertools import product
from collections import Counter
from csv import writer

c=2**53
observed=(0,0,2,4,8)
options=[[i for i in range(r-2,r+3) if float(c+i)==c+r] for r in observed]
counts=Counter()
with open('origins.csv','w',newline='') as f:
    w=writer(f)
    w.writerow(['a','b','c','d','e','population_variance'])
    for p in product(*options):
        v=exact_var(p)
        counts[v]+=1
        w.writerow([*p,v])
assert sum(counts.values())==36
roots=sorted(sqrt(v) for v in counts)
assert all(b-a > 0.002 for a,b in zip(roots,roots[1:]))
print(options,counts)
with open('controls.csv','w',newline='') as f:
    w=writer(f)
    w.writerow(['offset','last','stored_offsets','original_var','stored_var','tolerance','online_original','online_stored','encoded_orders','encoded_pass_original'])
    for k,last in [(2**46,8),(2**52,8),(c,8),(c+2,8),(c,6),(c,10),(c,12)]:
        data=BASE[:-1]+(last,)
        z=[int(float(k+i))-k for i in data]
        a,b=exact_var(data),exact_var(z)
        outcomes=[(tuple(float(k+i) for i in p),evaluate([k+i for i in p])[2]) for p in permutations(data)]
        for t in (0.00001,0.001,0.01):
            def ok(v,r):return v>=0 and abs(sqrt(v)-sqrt(r))<=t
            w.writerow([k,last,' '.join(map(str,z)),a,b,t,sum(ok(v,a) for _,v in outcomes),sum(ok(v,b) for _,v in outcomes),len(set(x for x,_ in outcomes)),len(set(x for x,v in outcomes if ok(v,a)))])
