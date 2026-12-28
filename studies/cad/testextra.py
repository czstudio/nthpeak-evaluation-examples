from audit import read,run,csv,D,Counter
from collections import defaultdict
rows=read()
mapped=[x for x in rows if x['s']!='4036']
expected={r[0]:r[6] for r in run(mapped)}
assert len(expected)==480
blocked=list(csv.DictReader(open('blocked.csv')))
assert {int(r['id']):(D(r['guess']) if r['guess'] else None) for r in blocked}==expected
assert sum(int(r['correct']) for r in blocked)==434
assert len({r['generator'] for r in blocked})==10
for r in rows:
 c=Counter(x['w'] for x in rows if x['s']!=r['s'] and x['d']==r['d'])
 if len(c)>1:assert c.most_common()[0][1]>c.most_common()[1][1]
groups=defaultdict(list)
for r in rows:groups[r['d'],r['p']].append(r['w'])
assert len(groups)==60 and all(max(Counter(x).values())*2>=len(x) for x in groups.values())
assert Counter(groups[10,D('1.5')])=={16:15,15:2,13:2,17:1}
assert len(rows)==490 and sum(r[-1] for r in run(rows))==444
print('Matched generator comparison, modes and pitch cells verified')
from audit import mode
pred=list(run(rows))
oracle={r['d']:mode([x for x in rows if x['d']==r['d']]) for r in rows}
assert sum(r[4]==oracle[r[2]] for r in pred)==449
assert sum(r[6] is None for r in pred)==5
assert all((r[6]==oracle[r[2]] if r[6]!=None else r[4]==oracle[r[2]]) for r in pred)
assert [(r[0],r[6],r[7]) for r in pred if r[6]!=r[7]]==[(176,90,None)]
print('Ceiling compared row by row and sole pitch change verified')
