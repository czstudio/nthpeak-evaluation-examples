from collections import Counter
want = [('A',40),('B',30),('C',50)]
got = [('A',30),('B',40),('C',50)]
for key in [lambda r:r[0],lambda r:r[1],lambda r:r]:
    a,b = (Counter(map(key,rows)) for rows in [want,got])
    print(a==b, 'missing', list((a-b).elements()),
          'extra', list((b-a).elements()))
