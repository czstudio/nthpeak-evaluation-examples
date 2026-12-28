"""Regenerate invoices.csv from Chen's Online Retail zip. Requires openpyxl."""
import csv,sys,io,zipfile,openpyxl
from collections import Counter,defaultdict
from decimal import Decimal as D
with zipfile.ZipFile(sys.argv[1]) as z:
 book=openpyxl.load_workbook(io.BytesIO(z.read('Online Retail.xlsx')),read_only=True,data_only=True)
 rows=book.active.values
 assert list(next(rows))==['InvoiceNo','StockCode','Description','Quantity','InvoiceDate','UnitPrice','CustomerID','Country']
 a=defaultdict(Counter);counts=Counter();items=Counter()
 for i,(invoice,stock,descr,q,dt,price,customer,country) in enumerate(rows,1):
  inv=str(invoice);p=D(str(price))*100
  if inv.upper().startswith('C'):counts['cancel']+=1
  elif q<=0:counts['qty']+=1
  elif p<=0:counts['price']+=1
  elif p!=int(p):counts['subpenny']+=1
  else:
   if str(stock) in ['POST','DOT','M','BANK CHARGES','C2','AMAZONFEE','B','S','D']:items[str(stock)]+=1
   assert int(q)==q
   a[dt.date().isoformat(),country,inv].update(lines=1,pence=int(p)*int(q));counts['used']+=1
 assert i==sum(counts.values())==541909
 print(items);print(i,counts,len(a),len(set(k[2] for k in a)))
 with open('invoices.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['date','country','invoice','lines','pence'])
  for key,r in sorted(a.items()):w.writerow([*key,r['lines'],r['pence']])
