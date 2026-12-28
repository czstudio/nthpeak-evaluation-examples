from windows import load,zipfile,csv,Counter,sys
from collections import defaultdict
from itertools import combinations
def run(archive):
 seen={};sources=defaultdict(list);tasks=defaultdict(list)
 with zipfile.ZipFile(archive) as z:
  for t in range(1,6):
   labs,a=load(z,t)
   for i,y in enumerate(labs):
    k=tuple(a[i*15:i*15+15]);g=seen.setdefault(k,len(seen)+1)
    sources[g].append((t,i+1,y));tasks[t].append(g)
 print(len(seen),Counter(map(len,sources.values())))
 print('conflicts within tasks',[(g,x) for g,x in sources.items() if any(len({y for t,_,y in x if t==u})>1 for u in tasks)])
 with open('groups.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['group','task','record','label','multiplicity','tasks'])
  for g,m in sources.items():
   for t,i,y in m:w.writerow([g,t,i,y,len(m),len({v[0] for v in m})])
 with open('cross.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['test','train','test_records','matched_test_records','distinct_matches','same_position'])
  for t in tasks:
   for u in tasks:
    if t==u:continue
    a,b=tasks[t],tasks[u]
    w.writerow([t,u,len(a),sum(k in b for k in a),len(set(a)&set(b)),sum(x==y for x,y in zip(a,b))])
 print('exact repeats across tasks',sum(len(m) for m in sources.values() if len({x[0] for x in m})>1))
if __name__=='__main__':run(sys.argv[1] if len(sys.argv)>1 else 'windows.zip')
