from audit import read,mode,Counter,defaultdict,csv
def match(rows,keys):
 groups=defaultdict(list)
 for r in rows:groups[tuple(r[k] for k in keys)].append(r)
 for key,g in sorted(groups.items()):
  bins=defaultdict(list)
  for r in g:bins[r['w']].append(r)
  cap=min(len(g)//2,len(g)-max(map(len,bins.values())))
  made=0
  while len(bins)>1:
   x,y=sorted(bins,key=lambda a:(-len(bins[a]),a))[:2]
   a,b=bins[x].pop(),bins[y].pop()
   assert a['s']!=b['s']
   for k in x,y:
    if not bins[k]:del bins[k]
   yield a,b
   made+=1
  assert made==cap
def run(rows):
 for strict in (False,True):
  for a,b in match(rows,['d','p']+['field']*strict):
   pool=[x for x in rows if x['s'] not in (a['s'],b['s']) and x['d']==a['d']]
   pick=mode(pool)
   yield ['field' if strict else 'thread',a['i'],b['i'],a['s'],b['s'],a['d'],a['p'],a['w'],b['w'],pick,int(pick in (a['w'],b['w']))]
if __name__=='__main__':
 rows=read()
 pairs=list(run(rows))
 with open('pairs.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow('panel left_id right_id left_series right_series diameter pitch left_width right_width guess hits'.split())
  w.writerows(pairs)
 for panel in ['thread','field']:
  g=[x for x in pairs if x[0]==panel]
  print(panel,len(g),sum(x[-1] for x in g),len({x[5] for x in g}),len({x[3] for x in g}|{x[4] for x in g}),len({(x[5],x[6]) for x in g}))
