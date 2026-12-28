from itertools import product
pairs = list(product((11.8,12.2),(11.5,11.7)))
for h,s in pairs:
    print(h,s,round(h-s,2),round(h-s,2)>=.2)
for corr, cases in [('same',pairs[::3]), ('independent',pairs),
                    ('opposite',pairs[1:3])]:
    p = sum(round(h-s,2)<.2 for h,s in cases)/len(cases)
    print(corr,'failure probability',p)
