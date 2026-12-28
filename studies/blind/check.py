"""Check every published pair and compare the panels, Python 3.10+."""
from pathlib import Path
import csv,itertools,collections
root=Path(__file__).parent
def read(name):
 with (root/(name+'.csv')).open() as f:return list(csv.DictReader(f))
rows={r['id']:r for r in read('conflicts')}
groups=collections.defaultdict(list)
for x in rows.values():groups[x['wording']].append(x)
edges=[(x,y) for block in groups.values() for x,y in itertools.combinations(block,2) if x['answer']!=y['answer'] and x['scene']!=y['scene']]
def check():
 assert len(rows)==11567 and len(groups)==4075 and len(edges)==10348
 assert all(len(set(x['guess'] for x in g))==1 for g in groups.values())
 out=[]
 for name in ['scenes','unique','low','high','fixed_low','fixed_high','balanced_low','balanced_high']:
  pairs=read(name);used=set();h=collections.Counter();words={};ops=collections.Counter()
  for p in pairs:
   a,b=[rows[p[k]] for k in ('left_id','right_id')]
   assert a['answer']!=b['answer'] and a['wording']==b['wording']
   for x in (a,b):
    assert x['scene'] not in used
    used.add(x['scene']);h[x['answer']]+=1;ops[x['operation']]+=1
   if name!='scenes':assert a['wording'] not in words
   words[a['wording']]=int(a['guess'] in (a['answer'],b['answer']))
  hits=sum(rows[p[k]]['answer']==rows[p[k]]['guess'] for p in pairs for k in ('left_id','right_id'))
  assert len(pairs)==(3654 if name=='scenes' else 3322)
  if name=='unique':ref=(set(words),h,ops)
  if name.startswith(('fixed','balanced')):assert set(words)==ref[0]
  if name.startswith('balanced'):assert (h,ops)==ref[1:]
  if name=='balanced_low':lo=words
  if name=='balanced_high':print('low to high',collections.Counter((lo[k],value) for k,value in words.items()))
  both=sum(all(rows[i]["answer"]==rows[i]["guess"] for i in p.values()) for p in pairs)
  assert both==0
  out.append([name,len(pairs),len(used),len(words),hits,hits/len(used),both])
 print('distinct labels',len(h),'operations',len(ops))
 with (root/'panels.csv').open('w',newline='')as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('panel pairs scenes wordings correct accuracy both_right'.split());w.writerows(out)
if __name__=='__main__':check()
