from collections import Counter,defaultdict
import csv
from decimal import Decimal as D
from fractions import Fraction as F
def mode(group):
 c=Counter(r['w'] for r in group)
 return min(c,key=lambda y:(-c[y],y)) if c else None
def read():
 return [dict(i=i,s=r['series'],d=D(r['diameter']),p=D(r['pitch']),w=D(r['width']),field=r['field'],name=r['designation']) for i,r in enumerate(csv.DictReader(open('dimensions.csv')),1)]
def run(rows):
 for r in rows:
  pool=[x for x in rows if x['s']!=r['s']]
  same=[x for x in pool if x['d']==r['d']]
  pitch=[x for x in same if x['p']==r['p']]
  unique={(x['s'],x['w']):x for x in same}
  width=mode(same)
  yield [r['i'],r['s'],r['d'],r['p'],r['w'],len(same),width,mode(pitch),mode(unique.values()),mode([x for x in same if x['field']==r['field']]),mode(pool),int(width==r['w'])]
if __name__=='__main__':
 rows=read()
 assert len({(x['s'],x['d'],x['p']) for x in rows})==len(rows)
 out=list(run(rows))
 with open('predictions.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow('id series diameter pitch target support diameter_mode pitch_mode series_width_vote same_field global_mode hit'.split())
  w.writerows(out)
 for i in range(6,11):print(i,sum(r[i]==r[4] for r in out),sum(r[i]!=None for r in out))
 by=defaultdict(list)
 for x in out:by[x[1]].append(x)
 print('macro',float(sum(F(sum(r[-1] for r in a),len(a)) for a in by.values())/len(by)))
 for s,a in by.items():print(s,len(a),sum(1-r[-1] for r in a))
 print('errors',Counter(x[2] for x in out if not x[-1]))
 print('conflicts',[(d,Counter(x[4] for x in out if x[2]==d)) for d in sorted({x[2] for x in out}) if len({x[4] for x in out if x[2]==d})>1])
