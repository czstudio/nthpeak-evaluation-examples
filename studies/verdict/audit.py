from pathlib import Path
from collections import Counter
from math import comb
from itertools import combinations
import csv
root=Path(__file__).parent
rows=list(csv.DictReader((root/'flags.csv').open()))
def write(name,header,data):
 with (root/name).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(data)
agents=['sonnet','gpt41','o4mini']
T=sorted({int(r['task'])for r in rows if r['action']!=''})
assert len(T)==43 and len(rows)==600
def val(r,field):return int(r[field])
data=[];tasks=[]
for a in agents:
 for bucket in ['nonempty','lookup','other','empty','all']:
  s=[r for r in rows if r['agent']==a and (bucket=='all' or r['kind']==bucket or (bucket=='nonempty' and r['kind']!='empty'))]
  # For the full panel, explicitly fall back to historical outcomes on empty lists.
  m=Counter((int(r['outcome']),int(r['action'] or r['outcome'])) for r in s)
  both,promote,demote,neither=[m[x] for x in [(1,1),(0,1),(1,0),(0,0)]]
  data.append([a,bucket,len(s),both,promote,demote,neither,both+demote,both+promote,sum(val(r,'db') for r in s)])
write('scores.csv','agent bucket runs both action_only outcome_only neither outcome action_or_fallback db',data)
for t in T:
 s=[r for r in rows if int(r['task'])==t]
 assert len(s)==12
 tasks.append([t,s[0]['kind'],sum(r['outcome']!=r['action'] for r in s),*[sum(int(r[k])for r in s if r['agent']==a)for a in agents for k in ['outcome','action']]])
write('tasks.csv','task kind changed sonnet_O sonnet_A gpt41_O gpt41_A o4mini_O o4mini_A',tasks)
result=[];influence=[]
for i,j in combinations(range(3),2):
 a,b=agents[i],agents[j]
 initial=sum(r[3+2*i]-r[3+2*j] for r in tasks)
 D=Counter({(0,initial):1})
 for r in tasks:
  diff=(r[4+2*i]-r[3+2*i])-(r[4+2*j]-r[3+2*j])
  influence.append([a,b,r[0],r[1],r[2],diff])
  D+=Counter({(k+1,v+diff):n for (k,v),n in D.items()})
 for k in range(44):
  dist=Counter({v:n for (m,v),n in D.items() if m==k})
  assert sum(dist.values())==comb(43,k)
  ahead=sum(n for v,n in dist.items() if v>0)
  result.append([a,b,k,min(dist),max(dist),ahead,dist[0],sum(dist.values()),ahead/comb(43,k)])
write('migration.csv','a b replaced minimum maximum ahead tied subsets ahead_fraction',result)
write('influence.csv','a b task kind changed margin_shift',influence)
guard=[]
for a in agents:
 for policy in ['action','block_cancel','keep_lookup_outcome','require_both','either']:
  ss=[r for r in rows if r['agent']==a and r['kind']!='empty']
  counts=Counter()
  for r in ss:
   x,y=int(r['outcome']),int(r['action'])
   z={'action':y,'block_cancel':y and not(r['kind']=='lookup' and int(r['cancel_call'])),'keep_lookup_outcome':x if r['kind']=='lookup' else y,'require_both':x*y,'either':max(x,y)}[policy]
   counts[x,int(z)]+=1
  guard.append([a,policy,counts[0,1],counts[1,0],counts[0,1]+counts[1,1]])
write('guards.csv','agent policy added removed passes',guard)
