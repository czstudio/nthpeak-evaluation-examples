"""Extract only the numerical subfield table and model labels from SuperGPQA v4."""
from pathlib import Path
import csv,fitz,re,sys
doc=fitz.open(sys.argv[1])
assert len(doc)==249 and '2502.14739v4' in doc[0].get_text()
def parse(start):
 out=[]
 for no in (start,start+1):
  lines=[(round(l['bbox'][0]),round(l['bbox'][1],1),''.join(z['text'] for z in l['spans']))for b in doc[no-1].get_text('dict')['blocks']for l in b.get('lines',[])]
  for x in [194,400]:
   part=sorted((y,t) for a,y,t in lines if abs(a-x)<=3 and t!='Subfield')
   text=' '.join(t for y,t in part)
   out.extend((i.strip(),j) for i,j in re.findall(r'(.+?)\(([\d.]+)\)',text))
 assert len(out)==285==len(dict(out))
 return dict(out)
sizes=parse(64)
result={}
for k in range(100,250,2):
 cap=doc[k-1].get_text().split('Back to')[0]
 name=cap.split('Model Scores Across Three Levels of Disciplines:')[-1].strip().rstrip('.').replace('\n',' ')
 assert len(name)<75 and name not in result,(k,name[-100:])
 result[name]=parse(k)
 assert result[name].keys()==sizes.keys()
with Path(__file__).with_name('scores.csv').open('w',newline='')as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['subfield','n',*result])
 for i,n in sizes.items():w.writerow([i,n,*[r[i] for r in result.values()]])
