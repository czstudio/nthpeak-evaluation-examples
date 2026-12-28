"""Two complete attempts per task, archive replay only."""
import csv,itertools,collections
from pathlib import Path
from statistics import mean
root=Path(__file__).parent
def read(name):
 with (root/name).open() as f:return list(csv.DictReader(f))
def write(name,cols,rows):
 with (root/name).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
names=['sonnet','gpt41','o4mini']
pair=[];summ=[];delta=[];profiles=[]
for domain in ['airline','retail','telecom']:
 rows=[r for r in read('patterns.csv') if r['domain']==domain]
 N=sum(int(r['tasks']) for r in rows)
 def wins(r,a,i):return (int(r[a])>>i)&1
 def total(fun):return sum(int(r['tasks'])*fun(r) for r in rows)
 for a in names:
  count=[total(lambda r:int(r[a]).bit_count()==c) for c in range(5)]
  passes=sum(i*x for i,x in enumerate(count))
  assert passes==int([r for r in read('sources.csv') if r['domain']==domain][names.index(a)]['passes'])
  profiles.append([domain,a,N,*count,passes,passes/(4*N),(N-count[0])/N,count[4]/N])
  d={}
  for b in names:
   for i,j in itertools.product(range(4),repeat=2):
    if a==b and i==j:continue
    first=total(lambda r:wins(r,a,i))
    rescue=total(lambda r:(1-wins(r,a,i))*wins(r,b,j))
    lost=total(lambda r:wins(r,a,i)*(1-wins(r,b,j)))
    d[b,i,j]=rescue
    pair.append([domain,a,b,i,j,first,rescue,lost,first+rescue])
   for mode in ['distinct','all','matched']:
    if a==b and mode!='distinct':continue
    vals=[v for (agent,i,j),v in d.items() if agent==b and (mode=='all' or (i==j)==(mode=='matched'))]
    same=passes/4
    summ.append([domain,a,b,mode,N,len(vals),same,mean(vals),mean(vals)/(N-same),(same+mean(vals))/N])
  for b in names:
   if a==b:continue
   changes={(i,j):d[b,i,j]-d[a,i,j] for i,j in itertools.permutations(range(4),2)}
   loo=[mean(v for ij,v in changes.items() if k not in ij) for k in range(4)]
   delta.append([domain,a,b,sum(changes.values()),mean(changes.values()),sum(v>0 for v in changes.values()),sum(v==0 for v in changes.values()),sum(v<0 for v in changes.values()),min(changes.values()),max(changes.values()),*loo])
write('profiles.csv','domain agent tasks zero one two three four total_passes single any4 all4',profiles)
write('pairs.csv','domain first second i j first_pass rescued spoiled union',pair)
write('summary.csv','domain first second pairing tasks pairs mean_first mean_rescue rescue_given_miss coverage',summ)
write('switch.csv','domain first second net_sum mean_gain wins ties losses worst best omit0 omit1 omit2 omit3',delta)
strata=[]
for domain in ['airline','retail','telecom']:
 for a,b in itertools.product(names,repeat=2):
  for c in range(5):
   block=[r for r in read('patterns.csv') if r['domain']==domain and int(r[a]).bit_count()==c]
   size=sum(int(r['tasks']) for r in block)
   # For each first miss remove its aligned second slot from the four choices.
   rescue=sum(int(r['tasks'])*((4-c)*int(r[b]).bit_count()-(int(r[b])&~int(r[a])).bit_count()) for r in block)
   lost=sum(int(r['tasks'])*(c*(4-int(r[b]).bit_count())-(int(r[a])&~int(r[b])).bit_count()) for r in block)
   strata.append([domain,a,b,c,size,rescue,lost])
  test=[r for r in pair if r[:3]==[domain,a,b] and r[3]!=r[4]]
  assert len(test)==12
  for i in [5,6]:assert sum(x[i] for x in strata[-5:])==sum(x[i+1] for x in test)
write('strata.csv','domain first second first_successes tasks rescued_sum spoiled_sum',strata)
gates=[]
for domain,a,b,mode,N,_,first,rescue,*_ in summ:
 if mode!='distinct':continue
 pool=[x for x in pair if x[:3]==[domain,a,b] and x[3]!=x[4]]
 R=sum(x[6] for x in pool);L=sum(x[7] for x in pool)
 for t,f in [(100,0),(80,10),(80,20),(100,100),(0,0)]:
  expected=first+(t*R-f*L)/1200
  if t==f==100:assert abs(expected-next(x[8]/4 for x in profiles if x[:2]==[domain,b]))<1e-10
  gates.append([domain,a,b,t,f,R,L,expected,expected/N,(t*(N-first)+f*first)/100])
write('gate.csv','domain first second catch_pct false_alarm_pct rescues losses mean_solved coverage mean_second_calls',gates)
