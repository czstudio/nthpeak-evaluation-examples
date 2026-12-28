from itertools import product
def wrong(seq, memory):
    return any(x in seq[:i] and x not in seq[max(0,i-memory):i]
               for i,x in enumerate(seq))
for m in (1,2,3):
    for n in range(1,9):
        bad = [s for s in product('XYZ',repeat=n) if wrong(s,m)]
        if bad:
            print(m,n,''.join(bad[0]),len(bad),'of',3**n)
            break
