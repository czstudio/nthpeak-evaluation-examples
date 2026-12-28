"""Poppler plain text check, independent of the PyMuPDF table coordinates."""
import re,csv,sys
from pathlib import Path
root=Path(__file__).parent
r=list(csv.reader((root/'scores.csv').open()))
pages=Path(sys.argv[1]).read_text().split('\f')
for j,n in enumerate([64]+list(range(100,250,2)),1):
 cells=[]
 for page in pages[n-1:n+1]:
  lines=page.splitlines()
  h=next(x for x in lines if x.count('Subfield')==2)
  cols=[h.index('Subfield'),h.rindex('Subfield')]
  for k,l in zip(cols,[h.rindex('Discipline'),300]):
   cells+=re.findall(r'\(([\d.]+)\)',' '.join(s[k:l]for s in lines))
 assert cells==[x[j] for x in r[1:]],n
print('Poppler matched 285 denominators and all 21375 printed percentages')
d={}
for line in pages[78].splitlines():
 row=line.split()
 if len(row)>=8 and all(re.fullmatch(r'\d+\.\d+',v)for v in row[-7:]):d[' '.join(row[:-7])]=row[-7:-5]
assert len(d)==75
for row in csv.DictReader((root/'ranks.csv').open()):
 name=row['model'].replace('Yi-Lighting','Yi-Lightning')
 assert d.pop(name)==[f"{float(row[x]):.2f}" for x in ['pooled_pct','equal_pct']],name
assert not d
print('All 150 pooled and equal-subfield percentages match Table 12')
