from itertools import product
for p,q in product([5,8],[7,9]):
    diff = (p-2)-(q-5)
    print(p,q,'gain margin',diff,'height margin',p-q)
