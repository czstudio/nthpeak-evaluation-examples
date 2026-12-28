"""Independent direct squared distances on a deterministic 101 × 30 subsample."""
import csv,sys,zipfile,numpy as np
from pathlib import Path
base=Path(__file__).parent
def load(n):
 with (base/(n+'.csv')).open() as f:return list(csv.DictReader(f))
with zipfile.ZipFile(sys.argv[1]) as z:
 a,b=[np.genfromtxt(z.open('optdigits.'+k),delimiter=',',dtype=np.int64)for k in ['tra','tes']]
ids={r['part']:list(map(int,r['zero_based_rows'].split())) for r in load('split')}
assert sorted(sum(ids.values(),[]))==list(range(3823))
assert [len(ids[k])for k in ['train','panel','check']]==[3000,500,323]
train=a[ids['train']]
for r in load('runs'):
 cols=list(map(int,r['features'].split()))
 ref=train[:,cols]
 for name,arr in [('panel',a[ids['panel']]),('check',a[ids['check']]),('writers',b)]:
  for i in np.linspace(0,len(arr)-1,10,dtype=int):
   nearest=np.square(ref-arr[i,cols]).sum(axis=1).argmin()
   assert int(train[nearest,64]==arr[i,64])==int(r[name][i])
print('3030 correctness flags checked using direct integer distances')
