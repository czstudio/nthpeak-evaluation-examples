"""Independently read DXF coordinate tokens and compare rational distances."""
from fractions import Fraction as F
from sweep import *
from collections import defaultdict
def parse(s):
 toks=s.splitlines();pairs=list(zip(toks[::2],toks[1::2]))
 circles=[];boxes={}
 for k,(code,typ) in enumerate(pairs):
  if code!='0' or typ not in ['LWPOLYLINE','CIRCLE']:continue
  ent=defaultdict(list)
  for c,val in pairs[k+1:]:
   if c=='0':break
   ent[c].append(val)
  if typ=='CIRCLE':circles.append(tuple(F(ent[i][0]) for i in ['10','20','40']))
  else:boxes[ent['8'][0]]=tuple(max(map(F,ent[i])) for i in ['10','20'])
 w,h=boxes['OUTLINE'];u,v=boxes['CUTOUT'];assert (u,v)==(34,12)
 assert len(circles)==4
 return int(all(abs(2*abs(x)-80)<=F(1,50) and abs(2*abs(y)-40)<=F(1,50)
  and abs(2*r-F(33,5))<=F(1,50) and min(w-abs(x),h-abs(y))>=6+r
  and (abs(x)-u)**2+(abs(y)-v)**2>=(6+r)**2 for x,y,r in circles))
if __name__=='__main__':
 n=0
 for r in csv.DictReader(open('sweep.csv')):
  g=map(int,[r['dx_um'],r['dy_um'],r['dd_um']])
  n+=1
  assert parse(plate(*g))==int(r['exact'])==int(r['revised'])
 for r in csv.DictReader(open('corners.csv')):
  g=map(int,[r['dx'],r['dy'],r['dd'],r['width_um'],r['height_um']])
  n+=1
  assert parse(plate(*g))==int(r['reference'])==int(r['revised'])
 assert n==12302
 print(f'Independent token reader agrees on {n:,} drawings')
 # An extra case outside the integer grid isolates the remaining clearance rounding.
 s=plate(0,0,0,98600,58600).replace('40.0000','40.00004')
 assert s.count('40.00004')==4
 with TemporaryDirectory() as t:
  p=Path(t)/'submicron.dxf'
  p.write_text(s)
  assert parse(s)==0 and revised(p)['harbor_reward']==1
  print('Known limit: 5.99996 mm rounds to 6.0000 and passes')
