from pathlib import Path
import csv,json,decimal
import sys
src=Path(__file__).parent
r=list(csv.DictReader((src/'values.csv').open()))
for y in ['2000','2010','2019','2023']:
 m,obs=json.loads(Path(sys.argv[1]).joinpath('year-'+y+'.json').read_text(),parse_float=decimal.Decimal)
 t={i['countryiso3code']:i['value'] for i in obs if i['date']==y and i['countryiso3code'] in {j['code'] for j in r}}
 assert len(t)==217==sum(i['countryiso3code'] in t for i in obs) and len(r)==217
 assert all(decimal.Decimal(i[y])==t[i['code']] for i in r)
 print(y,m['lastupdated'],len(r),'matched')
