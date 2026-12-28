"""Inspect two specified workbook IDs without printing a customer identifier."""
import sys,io,zipfile,xml.etree.ElementTree as ET
z=zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(sys.argv[1]).read('Online Retail.xlsx')))
strings=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
pair=[]
for _,r in ET.iterparse(z.open('xl/worksheets/sheet1.xml')):
 if not r.tag.endswith('}row'):continue
 def value(c):
  v=c.findtext('{*}v')
  return strings[int(v)] if c.get('t')=='s' else v
 if value(r[0]) in ('581483','C581484'):
  row={c.get('r')[0]:value(c) for c in r}
  pair.append(row)
  print({k:row[k] for k in 'ABDEF'})
 r.clear()
a,b=pair
print('same fields',[(k,a[k]==b[k]) for k in 'BCFGH'],'opposite quantities',int(a['D'])==-int(b['D']))

assert all(a[k]==b[k] for k in 'BCFGH') and int(a['D'])==-int(b['D'])==80995
assert round((float(b['E'])-float(a['E']))*1440)==12
