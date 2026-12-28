"""One illustrative disagreement, picked after reviewing the two tied masks."""
from analyze import R,root,emit
import itertools,csv,sys,zipfile,io
from collections import Counter
def read(z,key):
 return [list(map(int,x)) for x in csv.reader(io.TextIOWrapper(z.open('optdigits.'+key)))]
with zipfile.ZipFile(sys.argv[1])as z:train,test=read(z,'tra'),read(z,'tes')
with (root/'split.csv').open()as f:ids=list(map(int,next(csv.DictReader(f))['zero_based_rows'].split()))
a,b=37,60
pair=list(zip(R[a]['writers'],R[b]['writers']))
print(Counter(pair))
i=pair.index(('1','0'));q=test[i]
out=[['test',i,q[-1],'-',*q[:-1]]]
for mask in (a,b):
 pos=list(map(int,R[mask]['features'].split()))
 def dist(j):return sum((q[x]-train[j][x])**2 for x in pos)
 j=min(ids,key=dist)
 out.append([str(mask),j,train[j][-1],dist(j),*train[j][:-1]])
 assert (train[j][-1]==q[-1])==(mask==a)
emit('example','source row label sq_distance '+' '.join('x'+str(i)for i in range(64)),out)
print([r[:4]for r in out])
