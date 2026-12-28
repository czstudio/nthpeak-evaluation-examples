from grid import *
from math import comb
from fractions import Fraction as F
def verdict(mask,bits):
 return int(all(y=='1' or x=='0' for x,y in zip(mask,bits)))
def patterns():
 return [''.join(a) for a in product('01',repeat=8)]
if __name__=='__main__':
 counts=Counter(r['bits'] for r in csv.DictReader(open('grid.csv')))
 assert len(counts)==196
 masks=patterns();N=sum(counts.values())
 order=['starter','reference','move_only','wide_wrong_pitch','wall_x','wall_y','pitch_y','diameter','aperture','envelope','both_inner']
 with open('survivors.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['added','pass_count','distinct_signatures','surviving_masks'])
  for k in order:
   b=row(panel[k])
   masks=[m for m in masks if verdict(m,b)==int(b=='11111111')]
   w.writerow([k,len(masks),len({tuple(verdict(m,r) for r in counts) for m in masks}),' '.join(masks)])
   print(k,len(masks))
 assert set(masks)=={'11111111','11111101'}
 size=[counts['1'*i+'0'+'1'*(7-i)] for i in range(8) if i!=6]
 with open('random.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['random_negatives','favorable','total','fraction'])
  for n in (7,10,25,50,100,250,500,1000,2000,3000,4000,5000,6000,N-1):
   yes=sum((-1)**sum(b)*comb(N-1-sum(i*j for i,j in zip(b,size)),n) for b in product((0,1),repeat=7))
   total=comb(N-1,n)
   print(n,float(F(yes,total)));w.writerow([n,yes,total,float(F(yes,total))])
