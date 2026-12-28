"""Exhaust all single donor/recipient shifts, measured in question-equivalent weight."""
from analyze import C,names,S,N,T,emit,F
import itertools,collections
a,b=names[2],names[1]
delta=[x-y for x,y in zip(C[a],C[b])]
assert sum(delta)==1
rate=[F(x,n) for x,n in zip(delta,N)]
moves=[(rate[i]-rate[j],i,j) for i,j in itertools.permutations(range(len(S)),2)]
width,i,j=max(moves);print('max per unit',width,S[i],S[j], 'tie at',1/width)
rows=[];witness=[]
for units in (1,2,3,5,10,20,50):
 signs=collections.Counter()
 for change,i,j in moves:
  assert units<=N[i]
  v=1-units*change
  signs[(v>0)-(v<0)]+=1
  if units==2 and v<=0:witness.append([S[i],S[j],str(v)])
 rows.append([units,signs[1],signs[0],signs[-1],str(1-units*width)])
emit('transfer','units o1 tie zero worst_gap',rows)
emit('two','donor recipient remaining_gap',witness)
print(rows)
print('surplus and deficit',sum(max(x,0)for x in delta),sum(max(-x,0)for x in delta))
