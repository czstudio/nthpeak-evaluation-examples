"""Independent cross-check of full counts, plus two stress tests."""
import csv
from fractions import Fraction as F
def possible(n,done,labels):
    return {(done,n-done-s,s) for s in range(n-done+1)
            if [round(100*F(x,n)) for x in (done,n-done-s,s)]==labels}
observed={tuple(map(int,r[:6])) for r in list(csv.reader(open('tables.csv')))[1:]}
expected={f+p for f in possible(922,255,[28,35,37]) for p in possible(1477,571,[39,34,27])}
assert observed==expected and len(expected)==60
for _,o,u,_,b,c in observed:
    assert 87*F(u,u+c)>100*F(o,o+b)>83*F(u,u+c)
    assert u+c<826
# A constructed two-stratum allocation. Each pair = failures, passes.
hard=((100,20),(330,270))
easy=((222,480),(15,136))
for (x,y),(v,w) in (hard,easy):
    assert F(x,x+y)>F(v,v+w)
assert (255,100+222,330+15,571,20+480,270+136) in observed
assert F(322,822)<F(345,751)
print('All 60 feasible tables and the two-stratum reversal verified.')
for cost in [14,15,16]:
    wins=sum((100-cost)*F(u,u+c)>100*F(o,o+b) for _,o,u,_,b,c in observed)
    assert 0<wins<len(observed)
    print(cost,wins,'tables favor omission review. Table counts are not probabilities.')
