"""Generate a public worked-example worksheet and a separate answer key."""
import csv
rows=list(csv.DictReader(open('wide-cases.csv')))
tests=list(csv.DictReader(open('panels.csv')))
with open('exercise.csv','w',newline='') as f,open('key.csv','w',newline='') as g:
 w=csv.writer(f);k=csv.writer(g)
 w.writerow(['panel','case','amount_USD','approval_time','receipt_time','decision_I_H_A','decisive_field','reason','next_action'])
 k.writerow(['panel','case','wide_row','decision','reason'])
 for t in tests:
    if t['grid']!='wide' or t['distance'] not in ('1','3'):continue
    label=t['goal']+'-d'+t['distance']
    ids=sorted(map(int,t['ids'].split()),key=lambda i:(i*71+37)%131)
    for j,i in enumerate(ids,1):
        a=rows[i];price=int(a['cents']);v=a['contract']
        note='amount exempt' if price<=50000 else {'A':'timestamp absent','I':'approval before cutoff','H':'approval at or after cutoff'}[v]
        w.writerow([label,j,f'{price//100}.{price%100:02d}',a['approval'],a['receipt'],'','','',''])
        k.writerow([label,j,i,v,note])
# A policy outside the ten alternatives passes all four wide witness panels.
selected={int(i) for t in tests if t['grid']=='wide' and t['distance'] in ('1','3') for i in t['ids'].split()}
for i,a in enumerate(rows):
 if i not in selected and a['contract']=='H' and a['approval'].startswith('2027-01-01T01:30:00+00:00'):
    print('One untested record',i,a['cents'],a['approval']);break
print('distinct records',len(selected))
# A zero numeric UTC offset is a valid offset, but timedelta(0) is false in Python.
from datetime import datetime
def zero_bug(a):
    if int(a['cents'])<=50000:return 'I'
    if not a['approval']:return 'A'
    ts=datetime.fromisoformat(a['approval'])
    if not ts.utcoffset():return 'A'
    return 'I' if ts<datetime.fromisoformat('2027-01-01T00:00:00+00:00') else 'H'
errors={i for i,a in enumerate(rows) if zero_bug(a)!=a['contract']}
assert len(errors)==20 and not errors.intersection(selected)
print('Unlisted UTC bug passes all four example panels but fails',len(errors),'rows',sorted(errors))
# Keep receipt time fixed in a pair representing the same UTC instant.
assert rows[78]['contract']==rows[80]['contract']=='H' and zero_bug(rows[80])=='A'
assert datetime.fromisoformat(rows[78]['approval'])==datetime.fromisoformat(rows[80]['approval'])
