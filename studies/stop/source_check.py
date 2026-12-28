"""Read the nine original local JSON files directly. Check the full joint masks."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json,sys
folder=Path(sys.argv[1])
counts=Counter()
for domain in ['airline','retail','telecom']:
    tasks=defaultdict(dict)
    files=[r for r in csv.DictReader(open('sources.csv')) if r['domain']==domain]
    assert len(files)==3
    for j,r in enumerate(files):
        doc=json.loads((folder/r['url'].split('/')[-1]).read_bytes())
        rec=doc['simulations']
        assert len(rec)==4*int(r['tasks'])
        assert sum(z['reward_info']['reward'] for z in rec)==int(r['passes'])
        for z in rec:
            key=j,z['trial']
            t=tasks[z['task_id']]
            assert key not in t
            t[key]=str(int(z['reward_info']['reward']))
    for t in tasks.values():
        assert len(t)==12
        masks=tuple(int(''.join(t[j,k] for k in (3,2,1,0)),2) for j in range(3))
        counts[(domain,)+masks]+=1
expected=Counter()
for r in csv.DictReader(open('patterns.csv')):
    expected[r['domain'],int(r['sonnet']),int(r['gpt41']),int(r['o4mini'])]+=int(r['tasks'])
assert expected==counts and sum(counts.values())==278
print('Nine files, 278 joint masks, 3336 rewards checked')
