"""Rebuild both grids. Cross-check the intended rule against SQLite UTC conversion."""
import csv,sqlite3,subprocess,sys
db=sqlite3.connect(':memory:')
for p in ['', 'wide-']:
 subprocess.run([sys.executable,'-B','design.py']+(['--wide'] if p else []),check=True)
 for row in csv.DictReader(open(p+'cases.csv')):
    got=db.execute("""select case when ?<=50000 then 'I' when ?='' then 'A'
    when julianday(?)<julianday('2027-01-01T00:00:00Z') then 'I' else 'H' end""",
    (int(row['cents']),row['approval'],row['approval'])).fetchone()[0]
    assert got==row['contract']
 print(p or 'narrow','SQLite agrees')
