from math import sqrt
z = 1.95996398454
def lower(k,n):
    p = k/n
    return (p+z*z/(2*n)-z*sqrt(p*(1-p)/n+
            z*z/(4*n*n)))/(1+z*z/n)
for misses in (0,1,2,5):
    n = next(i for i in range(misses+1,500)
             if lower(i-misses,i)>.8)
    print('misses',misses,'first n',n,round(lower(n-misses,n),4))
