print('order first_page latest_publication')
from itertools import permutations
answers = 'ABBC'
for order in permutations('ABC'):
    first = sum(order[0]==x for x in answers)
    latest = sum(x=='C' for x in answers)
    print(''.join(order),first,latest,'out of',len(answers))
