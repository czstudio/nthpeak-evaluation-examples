from itertools import product
for scope,day in product(['domestic','international'],[0,1]):
    truth = ('C' if day else None) if scope=='international' else 'AB'[day]
    print(scope,'after' if day else 'before',truth or 'abstain')
