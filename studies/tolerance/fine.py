from sweep import *
from independent import parse
def fine(axis,um):
 tokens=plate(0,0,0).splitlines()
 inside=False
 for i in range(0,len(tokens),2):
  if tokens[i]=='0':inside=tokens[i+1]=='CIRCLE'
  if inside and tokens[i]==['10','20','40'][axis]:
   v=D(tokens[i+1]);tokens[i+1]=str(v+(1 if v>=0 else -1)*um/2000)
 return '\n'.join(tokens)+'\n'
with TemporaryDirectory() as t,open('fine.csv','w',newline='') as out:
 w=csv.writer(out,lineterminator='\n');w.writerow(['axis','delta_um','reference','legacy','revised','padded_float'])
 p=Path(t)/'control.dxf'
 for axis in range(3):
  for side in [-1,1]:
   for a in map(D,['19','19.999','20','20.0000001','20.001','21']):
    um=side*a;s=fine(axis,um);p.write_text(s)
    ref=parse(s);old=int(verify_file(p)['harbor_reward']);new=int(revised(p)['harbor_reward'])
    target=[80,40,6.6][axis];pad=int(abs(float(D(str(target))+um/1000)-target)<=.02+1e-9)
    assert ref==new==int(a<=20)
    w.writerow(['xyd'[axis],um,ref,old,new,pad])
