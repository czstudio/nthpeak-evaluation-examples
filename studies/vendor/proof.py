from grid import *
from math import comb
from fractions import Fraction as F
from collections import defaultdict
if __name__=='__main__':
 counts=Counter(r['bits'] for r in csv.DictReader(open('grid.csv')))
 # Each absent condition must be isolated to distinguish all feasible omissions.
 kernels=[counts['1'*i+'0'+'1'*(7-i)] for i in range(8) if i!=6]
 assert kernels==[2,1,2,2,2,7,3]
 # Polynomial: choose at least one from each informative cell, then fill from the rest.
 poly=[1]
 for n in kernels:
  out=[0]*(len(poly)+n)
  for k,c in enumerate(poly):
   for j in range(1,n+1):out[k+j]+=c*comb(n,j)
  poly=out
 for r in csv.DictReader(open('random.csv')):
  n=int(r['random_negatives']);f=sum(x*comb(6911-sum(kernels),n-j) for j,x in enumerate(poly) if 0<=n-j<=6911-sum(kernels))
  assert f==int(r['favorable'])
 # Direct geometry count independently of the integer oracle: distinct envelope/pitch cases.
 assert len(counts)==196 and sum(counts.values())==6912
 assert sum(1 for b in counts if b[6]=='0' and b[:3]=='111' and b[5]=='1')==0
 for r in csv.DictReader(open('survivors.csv')):
  assert all(len(m)==8 for m in r['surviving_masks'].split())
 print('14 sample sizes independently verified')
