"""Test two explicitly unlisted alternatives after the original panel design."""
import csv,itertools,math
from datetime import datetime
from collections import Counter
read=lambda p:list(csv.reader(open(p)))[1:]
small=read('cases.csv');wide=read('wide-cases.csv')
old={tuple(r[1:4]) for r in small}
retained=[r for r in wide if tuple(r[1:4]) in old]
assert len(retained)==80
six=[0,46,64,70,77,78]
assert [i for i in six if wide[i] not in retained]==[70]
assert len(set(zip(*(wide[i][4:] for i in six))))==11
def extended(r):
 v=r[4:]
 blind='H' if int(r[1])>50000 and r[2] else v[0]
 zero='A' if int(r[1])>50000 and r[2] and not datetime.fromisoformat(r[2]).utcoffset() else v[0]
 return v+[blind,zero]
with open('challenge.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['grid','rows','time_blind_errors','zero_errors','successful_12','total_12','screen_12'])
 for name,rows in [('narrow',small),('plus_one',retained+[wide[70]]),('wide',wide)]:
    vs=list(map(extended,rows))
    hits=[sum(v[0]!=v[j] for v in vs) for j in [-2,-1]]
    good=sum((-1)**bin(m).count('1')*math.comb(sum(all(v[0]==v[j+1] for j in range(10) if m>>j&1) for v in vs),12) for m in range(1024))
    w.writerow([name,len(rows),*hits,good,math.comb(len(rows),12),good/math.comb(len(rows),12)])
    print(name,hits,good/math.comb(len(rows),12))
for t in csv.DictReader(open('panels.csv')):
 if t['goal']=='screen':
    grid=wide if t['grid']=='wide' else small
    assert all(extended(grid[int(i)])[-2]==grid[int(i)][4] for i in t['ids'].split())
v=list(map(extended,wide))
witness=[32,64,78,74]
assert all(any(v[i][j]!=v[i][0] for i in witness) for j in range(1,13))
# Four disjoint witness sets for ask-before-amount, missing-include, inclusive and blind.
assert all(sum(row[0]!=row[j] for j in [9,8,4,11])<=1 for row in v)
print('Minimum after adding two rules:',witness)
print('At least two changes under iid 5%:',1-.95**17-17*.05*.95**16)
