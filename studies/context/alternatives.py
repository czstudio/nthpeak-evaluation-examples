"""Independent full-pool calculations. Supply the same JSON as extract.py."""
import csv,sys,json,re,math
from collections import Counter
def words(s):
    return re.findall(r'[0123456789abcdefghijklmnopqrstuvwxyz]+',s.lower())
base={(r['id'],r['rule']):int(r['last']) for r in csv.DictReader(open('ranks.csv'))}
with open('variants.csv','w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('id kind w0 w1 w2 w4 w8 w32 title bm25'.split())
    for row in json.load(open(sys.argv[1])):
        pool=row['context']
        if len(pool)!=10:continue
        gold={t for t,i in row['supporting_facts']}
        q=set(words(row['question']))
        terms=[Counter(words(' '.join([t]+sent))) for t,sent in pool]
        lengths=[sum(c.values()) for c in terms]
        avg=sum(lengths)/10
        idf={w:math.log(11/(0.5+sum(w in c for c in terms))) for w in sorted(q)}
        scores=[]
        for (title,_),c,n in zip(pool,terms,lengths):
            a=sum(w in c for w in q)
            t=sum(w in words(title) for w in q)
            bm=sum(v*c[w]*2.2/(c[w]+1.2*(.25+.75*n/avg)) for w,v in idf.items())
            scores.append([a+j*t for j in (0,1,2,4,8,32)]+[t,bm])
        # Count higher-scored or earlier tied unmarked passages directly.
        ranks=[2+sum(pool[j][0] not in gold and (s,-j)>min((v,-i) for i,v in enumerate(col) if pool[i][0] in gold) for j,s in enumerate(col)) for col in zip(*scores)]
        for k,i in [('all',0),('weighted',2),('title',6)]:assert base[row['_id'],k]==ranks[i]
        out.writerow([row['_id'],row['type'],*ranks])
