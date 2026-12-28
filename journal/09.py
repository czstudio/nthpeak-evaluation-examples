from itertools import product
scores = {}
for image,grader in product([0,1],repeat=2):
    scores[image,grader] = int(not (image and grader))
    print('image',image,'grader',grader,
          'unchanged patch passes',int(not (image and grader)))
# Last cell minus both single changes plus the baseline
print('interaction',scores[1,1]-scores[1,0]-scores[0,1]+scores[0,0])
