"""From the official UCI Optdigits zip, with NumPy. No network or model API."""
from pathlib import Path
import csv,sys,zipfile,random,numpy as np
root=Path(__file__).parent
with zipfile.ZipFile(sys.argv[1]) as z:
 def read(s):return np.loadtxt(z.open('optdigits.'+s),delimiter=',',dtype=np.int32)
 train,test=read('tra'),read('tes')
assert (train.shape,test.shape)==((3823,65),(1797,65))
rng=random.Random(20261229)
order=rng.sample(range(len(train)),len(train))
ref=train[order[:3000]]
evals=np.vstack([train[order[3000:]],test])
masks=[sorted(rng.sample(range(64),20)) for _ in range(100)]
assert len(set(map(tuple,masks)))==100
def predict(indices):
 # Float32 represents these sums of integer products exactly. First min breaks distance ties.
 x=np.ascontiguousarray(ref[:,indices],dtype=np.float32)
 y=np.ascontiguousarray(evals[:,indices],dtype=np.float32)
 assert min(x.min(),y.min())>=0 and max(x.max(),y.max())<=16
 d=y@x.T
 d*=-2;d+=np.sum(x*x,axis=1)
 return ref[d.argmin(axis=1),64]
with (root/'runs.csv').open('w',newline='')as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('id features panel check writers'.split())
 for i,mask in enumerate(masks+[list(range(64))]):
  pred=predict(mask)
  bits=''.join(map(str,(pred==evals[:,64]).astype(int)))
  w.writerow([i,' '.join(map(str,mask)),bits[:500],bits[500:823],bits[823:]])
with (root/'split.csv').open('w',newline='')as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['part','zero_based_rows'])
 for name,ids in [('train',order[:3000]),('panel',order[3000:3500]),('check',order[3500:])]:w.writerow([name,' '.join(map(str,ids))])
print('101 masks × 2620 predictions')
