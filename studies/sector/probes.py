import csv,itertools
rules={'read':(0,1),'invert':(1,0),'first':(0,0),'second':(1,1)}
inputs=[(0,0),(1,0),(1,1),(0,1)]
with open('rules.csv','w',newline='',encoding='utf-8') as f,open('probes.csv','w',newline='',encoding='utf-8') as g:
    w=csv.writer(f,lineterminator="\n");v=csv.writer(g,lineterminator="\n")
    w.writerow(['segment','angle','A','B','C','D'])
    v.writerow(['cards','numeric_signatures','pass_fail_signatures','perfect_rules'])
    rows=[]
    for a,b in itertools.product(rules,repeat=2):
        row=[(12,6)[rules[a][x]]**2*(60,120)[rules[b][y]]//360 for x,y in inputs]
        rows.append(row);w.writerow([a,b]+row)
    for size in range(1,5):
        for ids in itertools.combinations(range(4),size):
            values=[tuple(r[i] for i in ids) for r in rows]
            flags=[tuple(x==y for x,y in zip(r,values[0])) for r in values]
            v.writerow([''.join('ABCD'[i] for i in ids),len(set(values)),len(set(flags)),sum(map(all,flags))])
