import csv,json,zipfile,io
from pathlib import Path
def stream(z,split):
 with io.TextIOWrapper(z.open('CLEVR_v1.0/questions/CLEVR_'+split+'_questions.json'),encoding='utf-8') as f:
  decoder=json.JSONDecoder();buf=f.read(65536).split('"questions": [',1)[1]
  while True:
   buf=buf.lstrip(', \n\r\t')
   if buf.startswith(']'):return
   if len(buf)<4096:buf+=f.read(65536)
   try:q,n=decoder.raw_decode(buf)
   except json.JSONDecodeError:
    more=f.read(65536)
    if not more:raise
    buf+=more;continue
   yield q
   buf=buf[n:]
from collections import Counter,defaultdict
import sys,re
root=Path(__file__).parent
def key(q):
 w=re.findall(r'[a-z0-9]+',q.lower())
 return tuple(w[:2]+w[-2:])
def pick(h):return min(h,key=lambda a:(-h[a],a))
with zipfile.ZipFile(sys.argv[1]) as z:
 val=[(q['question_index'],q['image_index'],q['question'],q['answer'],q['program'][-1]['function']) for q in stream(z,'val')]
 assert len(val)==149991
 exact=defaultdict(Counter);short=defaultdict(Counter);global_counts=Counter()
 target=defaultdict(Counter)
 for i,j,q,a,k in val:target[q][a]+=1
 for r in stream(z,'train'):
  q,a=r['question'],r['answer']
  if q in target:exact[q][a]+=1
  short[key(q)][a]+=1;global_counts[a]+=1
 assert sum(global_counts.values())==699989
fallback=pick(global_counts);groups={};stats=defaultdict(Counter)
with (root/'conflicts.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('id scene wording answer guess operation modes'.split())
 for i,j,q,a,k in val:
  h=exact[q] or short[key(q)] or global_counts
  guess=pick(h);modes=sorted(x for x in h if h[x]==h[guess])
  if len(target[q])>1:w.writerow([i,j,groups.setdefault(q,i),a,guess,k,' '.join(modes)])
  for tag in ['all','seen' if exact[q] else 'unseen','conflict' if len(target[q])>1 else 'consistent','singleton' if sum(target[q].values())==1 else 'repeat']:
   h=stats[tag];h['rows']+=1;h['correct']+=guess==a;h['constant']+=fallback==a;h['oracle']+=pick(target[q])==a
with (root/'baseline.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['subset','rows','correct','constant','oracle'])
 for k,h in sorted(stats.items()):w.writerow([k,*[h[x] for x in ['rows','correct','constant','oracle']]])
print(len(target),'wordings,',len(groups),'conflicting wordings')
