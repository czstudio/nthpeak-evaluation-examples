print('copies pooled trial_mean')
from fractions import Fraction as F
for copies in [1, 2, 10, 100]:
    pooled = F(9*copies+1, 10*copies+2)
    macro = (F(9,10)+F(1,2))/2
    print(copies, round(float(pooled),4), float(macro))
