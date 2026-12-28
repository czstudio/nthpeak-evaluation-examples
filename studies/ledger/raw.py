"""Independent XML path for this dated UCI workbook only. Python stdlib."""
import sys,io,zipfile,datetime,xml.etree.ElementTree as ET
from decimal import Decimal
from audit import read
z=zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(sys.argv[1]).read('Online Retail.xlsx')))
strings=[''.join(item.itertext()) for item in ET.fromstring(z.read('xl/sharedStrings.xml'))]
values={}
for _,r in ET.iterparse(z.open('xl/worksheets/sheet1.xml')):
 if not r.tag.endswith('}row') or r.get('r')=='1':continue
 fields={}
 for c in r:
  name=c.get('r')[0]
  if name not in 'ADEFH':continue
  val=c.findtext('{*}v')
  if val is not None:fields[name]=strings[int(val)] if c.get('t')=='s' else val
 r.clear()
 q=int(fields['D']);price=Decimal(str(float(fields['F'])))*100
 if fields['A'].upper().startswith('C') or q<=0 or price<=0 or price%1:continue
 date=datetime.date(1899,12,30)+datetime.timedelta(days=int(float(fields['E'])))
 key=(date.isoformat(),fields['H'],fields['A'])
 count,total=values.get(key,(0,0))
 values[key]=count+1,total+q*int(price)
assert values=={(d,c,i):(l,v) for d,c,l,i,v in read()}
print('XML read matched',len(values),'keyed totals and counts')
