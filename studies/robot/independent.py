"""Independent record parser, integer distances, and exact leave-one-out checks."""
import re,sys,zipfile
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import numpy as np
import csv
refs=list(csv.DictReader(open('neighbors.csv')))
data=[]
with zipfile.ZipFile(sys.argv[1]) as z:
 for t in range(1,6):
  tokens=z.read(f'lp{t}.data').decode().split()
  assert len(tokens)%91==0
  labels=np.array(tokens[::91]);x=np.array([int(v) for i,v in enumerate(tokens) if i%91]).reshape(-1,90)
  assert len(labels)==len(x)
  data.append(x)
  obs=x.reshape(-1,6).astype(np.int64)
  a=np.einsum('ij,ij->i',obs,obs)
  dist=a[:,None]+a[None,:]-2*obs@obs.T
  assert dist.min()==0
  np.fill_diagonal(dist,2**60)
  y=np.repeat(labels,15)
  subset=[r for r in refs if int(r['task'])==t]
  assert len(subset)==len(obs)
  for i,r in enumerate(subset):
   near=np.flatnonzero(dist[i]==dist[i].min())
   assert F(int((y[near]==y[i]).sum()),len(near))==F(r['frame_accuracy'])
   assert F(int((near//15==i//15).sum()),len(near))==F(r['same_weight'])
  for j in range(len(labels)):dist[15*j:15*j+15,15*j:15*j+15]=2**60
  for i,r in enumerate(subset):
   near=np.flatnonzero(dist[i]==dist[i].min())
   assert F(int((y[near]==y[i]).sum()),len(near))==F(r['record_accuracy'])
  print(t,len(x),len(np.unique(x,axis=0)))
assert np.array_equal(data[1],data[2])
assert len(np.unique(np.vstack(data),axis=0))==251
assert np.isin(np.ascontiguousarray(data[4]).view('V720'),np.ascontiguousarray(np.vstack(data[1:4])).view('V720')).sum()==163
print('Two protocols and all 6945 queries agree')
