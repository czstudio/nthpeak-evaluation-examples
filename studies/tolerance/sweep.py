from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from decimal import Decimal as D
from collections import Counter
import csv
from legacy import verify_file
from revised import verify_file as revised
from draw import build_dxf
def plate(dx,dy,dd,wx=100000,hy=60000):
 return build_dxf(wx/1000,hy/1000,80+dx/1000,40+dy/1000,hole_r=3.3+dd/2000)
def exact(dx,dy,dd,w=100000,h=60000):
 return int(max(abs(dx),abs(dy),abs(dd))<=20 and w-80000-dx-6600-dd>=12000 and h-40000-dy-6600-dd>=12000 and (12000+dx)**2+(16000+dy)**2>=(18600+dd)**2)
if __name__=='__main__':
 with TemporaryDirectory() as t,open('sweep.csv','w',newline='') as f:
  p=Path(t)/'drawing.dxf';wr=csv.writer(f,lineterminator='\n')
  wr.writerow(['dx_um','dy_um','dd_um','exact','original','loose','decimal','revised'])
  c=Counter()
  for x,y,d in product(range(-22,23,2),repeat=3):
   p.write_text(plate(x,y,d))
   r=verify_file(p)
   ref=exact(x,y,d)
   vals=[float(r['pitch_mm'][0]),float(r['pitch_mm'][1]),float(2*float(f'{3.3+d/2000:.4f}'))]
   loose=int(all(abs(a-b)<=.02+1e-9 for a,b in zip(vals,[80,40,6.6])))
   dec=int(all(abs(D(str(a))-D(str(b)))<=D('.02') for a,b in zip(vals,[80,40,6.6])))
   new=int(revised(p)["harbor_reward"])
   assert loose==dec==new==ref
   old=int(r['harbor_reward']);c[ref,old]+=1;wr.writerow([x,y,d,ref,old,loose,dec,new])
  print(c)
  for i in range(3):
   for v in [-20,20]:
    g=[0,0,0];g[i]=v;p.write_text(plate(*g));print(g,verify_file(p)['harbor_reward'])
