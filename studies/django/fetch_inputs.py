"""Download archived text files for review. No patch is applied or run here."""
from pathlib import Path
from urllib.request import urlopen
import csv,json
root=Path(__file__).resolve().parent
with (root/'sources.csv').open() as f:
    sources=[(x['local_input'],x['public_url']) for x in csv.DictReader(f)
             if x['local_input'].endswith(('/patch.diff','/report.json'))]
assert len(sources)==len(set(p for p,u in sources))==22
for rel,url in sources:
    name,filename=rel.split('/')
    assert name not in ('','.','..') and filename in ('patch.diff','report.json')
    assert url=='https://swe-bench-submissions.s3.amazonaws.com/bash-only/20260217_mini-v2.0.0_'+name+'/logs/django__django-15382/'+filename
    output=root/'inputs'/rel
    if output.exists():continue
    with urlopen(url,timeout=45) as response:body=response.read()
    if filename=='report.json':
        obj=json.loads(body)
        assert obj.get('django__django-15382',obj)['resolved'] is True
    else:assert b'diff --git' in body
    output.parent.mkdir(exist_ok=True,parents=True)
    output.write_bytes(body)
    print(rel)
