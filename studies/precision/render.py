"""Render one question with and without a redundant-looking change column."""
import csv,sys
from decimal import Decimal as D,ROUND_HALF_UP
from pathlib import Path
root=Path(__file__).parent
def read(name):
 with (root/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def draw(n):
 q=read('questions')[n-1];k=read('key')[n-1]
 assert int(q['id'])==int(k['id'])==n
 raw={r['code']:r for r in read('values')}
 parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 260" width="680" height="260" font-family="sans-serif" font-size="25"><rect width="680" height="260" fill="#fafaf6"/>']
 marks=[]
 for i,x in enumerate('AB'):
  c=raw[k['code_'+x]];y=120+i*80
  change=(D(c['2023'])-D(c['2000'])).quantize(D('0.1'),rounding=ROUND_HALF_UP)
  for pos,value in [(40,x),(150,q[x+'0']),(330,q[x+'1'])]:
   parts.append(f'<text x="{pos}" y="{y}" fill="#173d42">{value}</text>')
  marks.append(f'<text x="510" y="{y}" fill="#92431b">{change:+}</text>')
 for pos,value in [(150,'2000'),(330,'2023')]:
  parts.append(f'<text x="{pos}" y="50" fill="#173d42">{value}</text>')
 marks.append('<text x="510" y="50" fill="#92431b">Change</text>')
 for label,extra in [('plain',[]),('annotated',marks)]:
  Path(f'{n}-{label}.svg').write_text('\n'.join(parts+extra+['</svg>']))
if __name__=='__main__':draw(int(sys.argv[1]) if len(sys.argv)>1 else 21019)
