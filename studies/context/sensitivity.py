import csv,math
data=list(csv.DictReader(open('variants.csv')))
assert len(data)==len({r['id'] for r in data})==7345
with open('sensitivity.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['kind','k','rule','pairs','n','percent','net_vs_title_pp','iid_se_pp'])
    for kind in ('both','bridge','comparison'):
        sub=[r for r in data if kind in ('both',r['kind'])]
        n=len(sub)
        for k in range(2,11):
            for key in list(data[0])[2:]:
                hits=sum(int(r[key])<=k for r in sub)
                diff=[(int(r[key])<=k)-(int(r['title'])<=k) for r in sub]
                net=sum(diff)
                se=math.sqrt((sum(d*d for d in diff)-net**2/n)/(n*(n-1)))
                w.writerow([kind,k,key,hits,n,round(100*hits/n,5),round(100*net/n,5),round(100*se,5)])
