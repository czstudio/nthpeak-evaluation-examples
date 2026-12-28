from itertools import combinations
families = 'AABBCCDD'
for k in (2,4,6):
    draws = list(combinations(range(8), k))
    clean = sum(not ({families[i] for i in s} &
                 {families[i] for i in range(8) if i not in s})
                for s in draws)
    print(k,clean,len(draws),round(clean/len(draws),4))
