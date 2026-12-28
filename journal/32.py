print('visits target lost_flag_pass global_lock_pass')
from itertools import product
for actions in product('AB',repeat=2):
    expected = 7*len(set(actions))
    lost = 7 + 7*int(actions[1] not in set())
    locked = 7 + 7*int(actions[1] not in {'A','B'})
    print(''.join(actions),expected,lost==expected,locked==expected)
