import csv
from collections import Counter
rows=list(csv.DictReader(open('packages.csv')))
assert len(rows)==64
for r in rows:
    missing={v for k,v in [('voice','audio'),('locale','alternate_font'),('theme','theme_image'),('archive','unused_demo')] if int(r[k])}
    assert set(r['complete_missing'].split())==missing|{'font'}
    assert set(r['after_font'].split())==missing
    assert set(r['shallow_missing'].split())==(missing-{'theme_image'})|({'font'} if int(r['mirror']) else set())
with open('coverage.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['review','missing_0','missing_1','missing_2','missing_3','missing_4','missing_5'])
    for k in ('shallow_missing','complete_missing','after_font'):
        c=Counter(len(r[k].split()) for r in rows)
        w.writerow([k,*[c[i] for i in range(6)]])
