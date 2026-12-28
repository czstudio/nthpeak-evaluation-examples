from fractions import Fraction as F
import csv
from collections import Counter
def read(name):return list(csv.DictReader(open(name+'.csv')))
a=read('groups')
assert len(a)==463 and len({x['group'] for x in a})==251
assert Counter(Counter(x['group'] for x in a).values())=={1:89,2:116,3:44,4:1,6:1}
assert sum(int(x['tasks'])>1 for x in a)==374
assert [x['label'] for x in a if x['task']=='5' and x['record'] in ['45','46']]==['collision_in_tool','collision_in_part']
assert all(int(x['lp5_matched'])==(164 if int(x['samples'])<=11 else 163) for x in read('prefix'))
ex,=[r for r in read('exposure') if r['scope']=='all' and r['heldout']=='93']
e=F()
for k in Counter(x['group'] for x in a).values():
 p=F(1)
 for i in range(1,k):p*=F(93-i,463-i)
 e+=F(93,463)*k*(1-p)
assert e==F(ex['expected_exposed'])
for t,r in enumerate(read('summary'),1):
 b=read('matched')[t-1];s=read('stress')[(t-1)*5];g=read('guard')[(t-1)*8:t*8]
 assert r['frame_accuracy']==b['frame']==s['frame']==g[0]['accuracy']
 assert r['record_accuracy']==b['record']==s['record']==g[-1]['accuracy']
 assert abs(F(b['swap'])-F(b['frame']))<F(4,10000)
 assert int(b['training_frames'])==15*(int(r['records'])-1)
 assert int(r['frames'])==int(r['records'])*15
 assert F(r['shuffle_frame'])==F(r['shuffle_record'])+(1-F(r['shuffle_record']))*F(r['same_weight'])
assert sum(int(i['choices']) for i in read('matched'))==784260
print('Exposure, prefix, class conflict and score controls match')
from windows import load,zipfile
with zipfile.ZipFile('windows.zip') as z:
 a,b,c=load(z,2),load(z,3),load(z,5)
 assert c[1][44*15]==(-12,-20,109,27,-44,-14)
 assert c[1][44*15:45*15]==c[1][45*15:46*15]
 counts=Counter(zip(a[0],b[0]))
 assert counts['normal','ok']==20 and counts['left_col','slightly_moved']==5 and counts['left_col','moved']==4
assert [round(float(F(r['accuracy']))*100,2) for r in read('guard')[:8]]==[81.18,78.14,75.67,73.43,70.56,69.19,68.73,68.56]
print('Opening record, label mapping and exclusion radii verified')
