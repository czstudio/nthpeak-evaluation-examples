"""Post-hoc controls for every pair with pooled gap at most 0.1 percentage point."""
from analyze import names,N,T,C,tot,F,macro,emit
import itertools,bisect
out=[]
for a,b in itertools.combinations(names,2):
 if tot[a]<tot[b]:a,b=b,a
 gap=tot[a]-tot[b]
 if 1000*gap>T:continue
 assert gap>0
 rates=sorted(F(x-y,n) for x,y,n in zip(C[a],C[b],N))
 width=max(rates)-min(rates)
 counts=[]
 for budget in (2,10,50):
  # For each donor r, count recipients s with s < r - gap/budget.
  counts.append(sum(bisect.bisect_left(rates,r-F(gap,budget)) for r in rates))
 out.append([a,b,gap,int(macro[a]<macro[b]),str(gap/width),*counts])
out.sort(key=lambda r:r[2])
emit('near','leader other lead equal_reverses unconstrained_tie_units reversed_2 reversed_10 reversed_50',out)
assert out[0][-3:]==[2,10285,32440]
