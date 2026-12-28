print('ref out max_rule additive_rule symmetric_rule')
from math import isclose
for ref,out in [(1,-1),(100,103),(10000,10101)]:
    err = abs(out-ref)
    rel = .01*abs(ref)
    print(ref,out,err<=max(2,rel),err<=2+rel,
          isclose(out,ref,abs_tol=2,rel_tol=.01))
