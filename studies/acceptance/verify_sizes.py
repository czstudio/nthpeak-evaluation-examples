"""Pass the directory produced by ../swebench/fetch.py as the first argument."""
from pathlib import Path
from collections import Counter
import csv,json,sys
from sampling import names,sizes,root
files=[r['source'] for r in csv.DictReader((root/'sources.csv').open()) if r['role']=='panel membership']
assert len(set(files))==len(files)==11
first=None
for run in files:
 ids=set(json.loads((Path(sys.argv[1])/(run+'.json')).read_text()))
 if first is None:first=ids
 assert first==ids
 assert Counter(i.rsplit('-',1)[0] for i in ids)==dict(zip(names,sizes))
print('11 runs, same 500 IDs, 12 verified repository counts')
