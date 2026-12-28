"""Fetch two published per-instance summaries at the pinned revision."""
from pathlib import Path
from urllib.request import urlopen
import json
base='https://raw.githubusercontent.com/SWE-bench/experiments/'
revision=Path('revision.txt').read_text().strip()
assert revision=='40f164d5b8f1d249bf95a6df8b74b577fd8e519d'
raw=Path('raw')
raw.mkdir(exist_ok=True)
for model in ('minimax-2-5','gemini-3-flash'):
    run='20260217_mini-v2.0.0_'+model+'-high'
    url=base+revision+'/evaluation/verified/'+run+'/per_instance_details.json'
    with urlopen(url,timeout=45) as response:
        data=response.read()
    assert len(json.loads(data))==500
    (raw/(run+'.json')).write_bytes(data)
