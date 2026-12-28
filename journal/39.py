print('uniform_fraction tests_for_95_percent')
from math import ceil,log1p
for share in (1,.5,.1,.01,0):
    q = share*6/27
    print(share,ceil(log1p(-.95)/log1p(-q)) if q else 'never')
