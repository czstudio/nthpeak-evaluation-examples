"""Optional search for witnesses and lower bounds. SciPy >=1.9, NumPy."""
import numpy as np,csv
from itertools import combinations
from scipy.optimize import milp,LinearConstraint,Bounds
for p in ['','wide-']:
 x=np.array(list(csv.reader(open(p+'cases.csv')))[1:])[:,4:]
 for goal in ['contract','all']:
  pairs=[(i,j) for i,j in combinations(range(11),2) if goal=='all' or i==0]
  A=np.array([x[:,i]!=x[:,j] for i,j in pairs],dtype=int)
  if A.sum(1).min()==0:continue
  for d in [1,2,3,4,5]:
   r=milp(np.ones(len(x)),integrality=1,bounds=Bounds(0,1),constraints=LinearConstraint(A,d,np.inf))
   if not r.success:print(p,goal,d,'infeasible',A.sum(1).min());continue
   ids=np.nonzero(r.x>.5)[0].tolist()
   dual=milp(np.r_[-d*np.ones(len(pairs)),np.ones(len(x))],integrality=1,bounds=Bounds(0,1),constraints=LinearConstraint(np.c_[A.T,-np.eye(len(x))],-np.inf,1))
   print(p,goal,d,round(r.fun),ids,round(-dual.fun),[pairs[i] for i in np.nonzero(dual.x[:len(pairs)]>.5)[0]])
