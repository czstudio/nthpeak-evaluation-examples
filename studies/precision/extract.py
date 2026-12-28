"""Read the three World Bank API responses documented in README.md."""
from decimal import Decimal
from pathlib import Path
import sys,csv,json
base=Path(sys.argv[1])
def load(k):return json.loads((base/(k+'.json')).read_text(),parse_float=Decimal)
m,rows=load('life')
assert m['pages']==1 and m['total']==len(rows)
meta=load('metadata')['source'][0]['concept'][0]['variable'][0]
assert meta['id']=='SP.DYN.LE00.IN' and any(x['id']=='License_Type' and x['value']=='CC BY-4.0' for x in meta['metatype'])
info,countries=load('members')
assert info['pages']==1
codes={x['id'] for x in countries if x['region']['id']!='NA'}
years=('2000','2010','2019','2023')
data={c:{} for c in codes}
for x in rows:
 c,y=x['countryiso3code'],x['date']
 assert x['indicator']['id']==meta['id']
 if c in codes and y in years:
  assert y not in data[c]
  data[c][y]=x['value']
with Path(__file__).with_name('values.csv').open('w',newline='')as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['code',*years])
 for c in sorted(data):w.writerow([c,*[data[c].get(y) for y in years]])
print(m['lastupdated'],len(codes),[sum(data[c].get(y)!=None for c in codes)for y in years])
