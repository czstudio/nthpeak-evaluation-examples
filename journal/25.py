print('k observed_counts expected_coverage')
from math import comb
for k in range(1,5):
    def score(c): return 1-comb(4-c,k)/comb(4,k)
    for counts in ([4,4]+[0]*6,[1]*8):
        print(k,counts,sum(map(score,counts))/8)
