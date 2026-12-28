from sweep import *
if __name__=='__main__':
 with TemporaryDirectory() as t,open('boundary.csv','w',newline='') as f,open('corners.csv','w',newline='') as h:
  q=Path(t)/'trial.dxf'
  w=csv.writer(f,lineterminator='\n');w.writerow(['axis','delta_um','float_error_mm','reference','legacy','revised'])
  for i,name in enumerate(['x','y','diameter']):
   for delta in [-22,-20,-18,0,18,20,22]:
    a=[0]*3;a[i]=delta;q.write_text(plate(*a))
    gold=exact(*a);old=int(verify_file(q)['harbor_reward']);new=int(revised(q)['harbor_reward'])
    target=[80.,40.,6.6][i]
    diff=abs(float(f'{target+delta/1000:.4f}')-target)
    assert gold==new and int(diff<=.02)==old
    w.writerow([name,delta,repr(diff),gold,old,new])
  c=csv.writer(h,lineterminator='\n');c.writerow(['width_um','height_um','dx','dy','dd','reference','legacy','revised'])
  for extra in [0,20,38,40,42]:
   num=Counter()
   for a in product([-20,0,20],repeat=3):
    dims=[98600+extra,58600+extra];q.write_text(plate(*a,*dims))
    gold=exact(*a,*dims);old=int(verify_file(q)['harbor_reward']);new=int(revised(q)['harbor_reward'])
    assert gold==new
    c.writerow([*dims,*a,gold,old,new]);num[gold,old]+=1
   print(extra,num)
