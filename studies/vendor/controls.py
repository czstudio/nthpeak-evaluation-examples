from grid import *
from math import hypot
if __name__=='__main__':
 with TemporaryDirectory() as t,open('extra.csv','w',newline='') as f:
  p=Path(t)/'control.dxf'
  out=csv.writer(f,lineterminator='\n');out.writerow(['case','expected','score','outer_mm','inner_mm'])
  examples=[]
  for width,height in product([98.6,99,100,102,104],[58.6,59,60,62,64]):
   examples.append((f'{width}x{height}',build_dxf(width,height,80,40),1))
  s=render(panel['reference'])
  examples.extend([('unit_declaration',s.replace('$INSUNITS\n70\n4','$INSUNITS\n70\n1'),0),('open_outline',s.replace('70\n1\n','70\n0\n',1),0),('hole_layer',s.replace('HOLES','GUIDE',1),0),('missing_hole',s[:s.rindex('0\nCIRCLE\n')]+'0\nENDSEC\n0\nEOF\n',0)])
  for name,text,expected in examples:
   p.write_text(text);v=verify_file(p)
   assert v['harbor_reward']==expected,name
   out.writerow([name,expected,int(v['harbor_reward']),v['min_outer_clearance_mm'],v['min_cutout_clearance_mm']])
  for g in product(*axes):
   x,y,d,w,h,u,v=g;p.write_text(render(g));a=verify_file(p)
   assert a['pitch_mm']==[x/10,y/10]
   assert a['min_outer_clearance_mm']==round(min(w-x-d,h-y-d)/20,4)
   assert a['min_cutout_clearance_mm']==round((hypot(x-u,y-v)-d)/20,4)
   assert a['cutout_preserved']==check(g)[5] and a['envelope_ok']==check(g)[7]
   assert a['naive_pitch_reward']==int(all(check(g)[:3]))
 print('25 reference-size variants, 4 structural negatives and 6912 intermediate outputs checked')
