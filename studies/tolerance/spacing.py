from sweep import *
with TemporaryDirectory() as t,open('spacing.csv','w',newline='') as f:
 p=Path(t)/'input.dxf';out=csv.writer(f,lineterminator='\n')
 out.writerow(['step_um','levels','admissible','old_hits','false_rejections','fraction'])
 for step in (20,10,5,4,2,1):
  levels=list(range(-20,21,step));hits=[]
  for i in range(3):
   n=0
   for d in levels:
    g=[0,0,0];g[i]=d;p.write_text(plate(*g));n+=int(verify_file(p)['harbor_reward']);assert revised(p)['harbor_reward']==1
   hits.append(n)
  a,b,c=hits;N=len(levels)**3
  assert (a,b,c)==(len(levels),len(levels)-2,len(levels)-1)
  out.writerow([step,a,N,a*b*c,N-a*b*c,1-a*b*c/N])
