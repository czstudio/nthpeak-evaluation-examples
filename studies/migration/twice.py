"""All lookup orders one or two moves from ABCDEFGH."""
from sweep import *
base=tuple(range(8))
steps=set(moves())
both=steps|{tuple(first[i] for i in second) for first in steps for second in steps}
both.discard(base)
hist=Counter(map(mask,both));out=[]
for m in range(256):
 n=sum(count for changed,count in hist.items() if not m&changed)
 assert (n==0)==(m.bit_count()>=7)
 out.append([m,probes(m),m.bit_count(),len(both),n])
for a,b in combinations(base,2):
 t=list(base);t[a],t[b]=t[b],t[a];assert tuple(t) in both
write('twice','mask slots size faulty missed',out)
print(len(both),[r for r in out if r[1]=='0246'])
