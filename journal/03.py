from itertools import product
for pitch, wall in product([False,True],repeat=2):
    simple = int(pitch)
    strict = int(pitch and wall)
    print('pitch',pitch,'wall',wall,'scores',simple,strict)
