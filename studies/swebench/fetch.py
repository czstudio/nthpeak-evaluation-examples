import json,subprocess,concurrent.futures,sys
from pathlib import Path
root=Path(__file__).resolve().parent
rev=(root/'revision.txt').read_text().strip()
cache=Path(sys.argv[1]) if len(sys.argv)>1 else root/'raw'
cache.mkdir(exist_ok=True)
def fetch(run):
 path=f'evaluation/verified/{run}/per_instance_details.json'
 file=cache/(run+'.json')
 if not file.exists():
  cmd=['curl','--retry','1','--max-time','22','-fsSL',f'https://raw.githubusercontent.com/SWE-bench/experiments/{rev}/{path}']
  r=subprocess.run(cmd,capture_output=True)
  data=r.stdout if not r.returncode else subprocess.check_output(['gh','api','-H','Accept: application/vnd.github.raw+json',f'repos/SWE-bench/experiments/contents/{path}?ref={rev}'])
  json.loads(data)
  file.write_bytes(data)
 d=json.loads(file.read_text())
 print(run,len(d),sum(x['resolved'] is True for x in d.values()),flush=True)
with concurrent.futures.ThreadPoolExecutor(5) as ex:list(ex.map(fetch,(root/'runs.txt').read_text().splitlines()))
