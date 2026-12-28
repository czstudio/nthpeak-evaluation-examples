"""Eight named conditions, integer tenths of a millimetre. No boundary floats."""
from itertools import product
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import csv,zipfile
from draw import build_dxf
from legacy import verify_file
names='pitch_x pitch_y diameter wall_x wall_y aperture opening_wall envelope'.split()
axes=[[780,800,820],[380,400,410,420],[64,66,68],[940,980,1000,1060],[560,580,600,660],[660,680,700,720],[220,240,260]]
def check(g):
 x,y,d,w,h,u,v=g
 return (x==800,y==400,d==66,w-x-d>=120,h-y-d>=120,(u,v)==(680,240),max(0,x-u)**2+max(0,y-v)**2>=(120+d)**2,w<=1040 and h<=640)
def render(g):
 x,y,d,w,h,u,v=g
 return build_dxf(w/10,h/10,x/10,y/10,u/10,v/10,d/20)
def row(g):
 return ''.join(str(int(x)) for x in check(g))
panel={'starter':(780,400,66,940,560,680,240),'move_only':(800,400,66,940,560,680,240),'reference':(800,400,66,1000,600,680,240),'wide_wrong_pitch':(780,400,66,1000,600,680,240)}
for name,idx,val in [('diameter',2,68),('pitch_y',1,410),('wall_x',3,980),('wall_y',4,580),('aperture',5,660),('envelope',3,1060),('both_inner',5,720)]:
 a=list(panel['reference']);a[idx]=val;panel[name]=tuple(a)
if __name__=='__main__':
 with TemporaryDirectory() as tmp,open('grid.csv','w',newline='') as f:
  p=Path(tmp)/'plate.dxf'
  out=csv.writer(f,lineterminator='\n');out.writerow(['x10','y10','d10','w10','h10','u10','v10','bits','score'])
  c=Counter()
  for g in product(*axes):
   p.write_text(render(g));res=verify_file(p)
   assert res['harbor_reward']==int(all(check(g))),g
   c[row(g)]+=1;out.writerow([*g,row(g),int(res['harbor_reward'])])
  print(sum(c.values()),len(c),[c['1'*i+'0'+'1'*(7-i)] for i in range(8)],c['11111111'])
  with open('panel.csv','w',newline='') as f,zipfile.ZipFile('drawings.zip','w') as z:
   out=csv.writer(f,lineterminator='\n');out.writerow(['drawing','bits','pitch_only','walls_only','full','outer_mm','inner_mm'])
   for name,g in panel.items():
    p.write_text(render(g));v=verify_file(p);bits=check(g)
    z.writestr(zipfile.ZipInfo(name+'.dxf'),p.read_bytes())
    out.writerow([name,row(g),int(v['naive_pitch_reward']),int(bits[3] and bits[4] and bits[6]),int(v['harbor_reward']),v['min_outer_clearance_mm'],v['min_cutout_clearance_mm']])
