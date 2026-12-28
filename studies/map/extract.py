"""Usage: python3 extract.py paper-v5.pdf paper-v5.html (pdftotext and bs4)."""
from bs4 import BeautifulSoup
from collections import Counter
from pathlib import Path
from decimal import Decimal
import csv,re,subprocess,sys
pdf=subprocess.check_output(['pdftotext','-layout',sys.argv[1],'-'],text=True)
assert '2611.38050v5' in pdf
rows=[s.split()[-14:] for s in pdf.splitlines() if re.search(r'(Python|Go|Rust|JavaScript|Java)\s+[PWSNR]\s+\d+\s+',s)]
html=BeautifulSoup(Path(sys.argv[2]).read_bytes(),'html.parser')
other=[[x.get_text('',strip=True) for x in r.select('td')][1:] for r in html.find(id='S9.T8').select('tbody tr')]
assert len(rows)==len(other)==150
counts=Counter();rates=[[] for _ in range(9)]
for row,alt in zip(rows,other):
    assert row==alt,(row,alt)
    n=int(row[2])
    for i,s in enumerate(row[5:]):
        tenths=int(Decimal(s)*10)
        matches=[a for a in range(n+1) if 2*abs(1000*a-tenths*n)<=n]
        assert len(matches)==1
        a=matches[0]
        rates[i].append(a/n)
        if i==0:counts[n,a]+=1
means=[round(sum(v)/1.5,1) for v in rates]
print('Table 8 means',means)
assert means==[61.7,47.1,44.3,43.0,40.3,37.7,30.9,25.4,22.5]
assert [v.count(1) for v in rates]==[7]+[0]*8
assert sum(n*c for (n,a),c in counts.items())==10234
with open('histogram.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['graded','accepted','libraries'])
    for (n,a),c in sorted(counts.items()):w.writerow([n,a,c])
