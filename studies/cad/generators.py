from audit import read,mode,csv,Counter,D
import re,sys,zipfile
from extract import rev,numbers
if len(sys.argv)>1:
 with zipfile.ZipFile(sys.argv[1]) as z:
  source=z.read('FreeCAD_FastenersWB-'+rev+'/ScrewMaker.py').decode().splitlines()
 with open('generators.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['series','generator','line'])
  for n in numbers:
   if n=="4036":
    assert not any("ISO4036" in line for line in source)
    continue
   (j,g),=[(j,m[1]) for j,line in enumerate(source,1) if (m:=re.search(r'"ISO'+n+r'":\s*\("[^"]+",\s*"([^"]+)"',line))]
   w.writerow([n,g,j])
gs={r['series']:r['generator'] for r in csv.DictReader(open('generators.csv'))}
rows=[r for r in read() if r["s"] in gs]
with open('blocked.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['id','generator','guess','target','correct','ratio_correct'])
 for a in rows:
  g=gs[a['s']]
  pick=mode([b for b in rows if gs[b['s']]!=g and b['d']==a['d']])
  w.writerow([a['i'],g,pick,a['w'],int(pick==a['w']),int(a['d']*D('1.5')==a['w'])])
out=list(csv.DictReader(open('blocked.csv')))
print(len(set(gs.values())),sum(int(x['correct']) for x in out),sum(not x['guess'] for x in out),sum(int(x['ratio_correct']) for x in out))
print(Counter(x['generator'] for x in out))
