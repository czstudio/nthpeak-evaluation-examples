"""Optional verification against a local arXiv v4 PDF using Poppler."""
import subprocess,sys
from recover import read
text=subprocess.check_output(['pdftotext','-layout',sys.argv[1],'-'],text=True)
assert '2606.11042v4' in text
lines=[s.split() for s in text.splitlines()]
for row in read('table'):
    assert list(row.values()) in lines,row['model']
for label,n in [('Easy',129),('Medium',159),('Hard',50)]:
    assert any(len(z)==4 and z[0]==label and z[2]==str(n) for z in lines)
print('Tables 1 and 2 match the v4 PDF')
