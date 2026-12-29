import csv,itertools,collections
counts={t:collections.Counter() for t in range(150,451,50)}
for p in itertools.permutations(range(11500,11701,25)):
    gaps=[x-y for x,y in zip(range(11800,12201,50),p)]
    for t,c in counts.items():
        c[sum(g<t for g in gaps)]+=1
with open('clearance.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow(['threshold_um','min_failed','max_failed','all_pass','total']+['fail_'+str(i) for i in range(10)])
    for t,c in counts.items():
        w.writerow([t,min(c),max(c),c[0],sum(c.values())]+[c[i] for i in range(10)])
