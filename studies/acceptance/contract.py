"""Find minimum deterministic fixed-size count plans on a 500-item manifest."""
from fractions import Fraction as F
from math import comb
from sampling import N,save

def accept(n,D,c,sensitivity=F(1)):
 total=F()
 for j in range(max(0,n+D-N),min(D,n)+1):
  weight=F(comb(D,j)*comb(N-D,n-j),comb(N,n))
  if sensitivity==1:
   if j<=c:total+=weight
  else:
   total+=weight*sum(comb(j,i)*sensitivity**i*(1-sensitivity)**(j-i)
                    for i in range(min(j,c)+1))
 return total

def find(s):
 # For a given n, take the smallest c allowed by the producer.
 # Increasing c cannot help the consumer.
 for n in range(1,N+1):
  c=next(k for k in range(6) if accept(n,5,k,s)>=F(95,100))
  if accept(n,25,c,s)<=F(1,20):return n,c
 raise ValueError('No feasible design')

if __name__=='__main__':
 plans=[]
 for sensitivity in [F(1),F(4,5)]:
  n,c=find(sensitivity)
  print(sensitivity,n,c)
  for a,b in [(56,0),(60,0),(n-1,c),(n,c),(n,c+1)]+([(139,3)] if sensitivity!=1 else []):
   plans.append([float(sensitivity),a,b,float(1-accept(a,5,b,sensitivity)),float(accept(a,25,b,sensitivity))])
 save('contract.csv',['sensitivity','reviews','accept_up_to','reject_if_five_in_lot','accept_if_25_in_lot'],plans)
