"""Select just the first dimension block. Preserve the source line and field."""
from pathlib import Path
import csv,re,zipfile,io,sys
from decimal import Decimal as D
rev='7e48c4e33ca441f99793f22a074e32de0906a168'
numbers='4014 4015 4016 4017 4018 4032 4033 4034 4035 4036 4161 4162 7040 7041 7043 7719 7720 8673 8674 8675 8676 8765 10511 10512 10513 10663 12125 12126 15071 15072 21670'.split()
def extract(z):
 yield ['series','line','designation','diameter','pitch','field','width']
 for n in numbers:
  file='FsData/iso'+n+('head' if n in ('4014','4017') else 'def')+'.csv'
  table=list(csv.reader(io.StringIO(z.read('FreeCAD_FastenersWB-'+rev+'/'+file).decode('utf-8-sig'))))
  i=next(i for i,row in enumerate(table) if row and row[0]=='Dia')
  h=table[i]
  field,=[x for x in h if x in ('s','s_nom','s_nom_max','s_max')]
  for line,row in enumerate(table[i+1:],i+2):
   if not row or not row[0]:break
   m=re.fullmatch(r'M([\d.]+)(?:x([\d.]+))?',row[0].strip('()'))
   assert m,(n,line,row)
   p=D(row[h.index('P')])
   if m[2]:assert D(m[2])==p,(n,row)
   yield [n,line,row[0],D(m[1]),p,field,D(row[h.index(field)])]
if __name__=='__main__':
 with zipfile.ZipFile(sys.argv[1]) as z,open('dimensions.csv','w',newline='') as f:
  csv.writer(f,lineterminator='\n').writerows(extract(z))
