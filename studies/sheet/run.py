# /// script
# requires-python = ">=3.10"
# dependencies = ["openpyxl==3.1.5"]
# ///
"""Run only the generated workbooks below. Use the bundled synthetic fixture only."""
import sys,csv,io,shutil,subprocess,tempfile,zipfile
from pathlib import Path
import openpyxl
root=Path(__file__).resolve().parent
q='Orders!B2'
p='Rates!B2'
cases={
 'product':f'={q}*{p}', 'reversed':f'={p}*{q}', 'fixed':60,
 'frozen_price':f'={q}*12','frozen_qty':f'=5*{p}',
 'linear':f'=12*({q}-5)+5*{p}',
 'round_price':f'={q}*ROUND({p},0)','round_total':f'=ROUND({q}*{p},0)',
 'truncate':f'=INT({q}*{p})','min_one':f'=MAX({q},1)*{p}',
 'cap_ten':f'=MIN({q},10)*{p}','min_price':f'={q}*MAX(12,{p})',
 'cap_price':f'={q}*MIN(13,{p})','discount':f'=IF({q}>=10,0.9,1)*{q}*{p}',
 'zero_fallback':f'=IF({p}=0,12,{p})*{q}',
 'both_up':f'=IF(AND({q}>5,{p}>12),5*{p}+12*({q}-5),{q}*{p})',
 'small_order':f'=IF(AND({q}>0,{q}<5),{q}*{p}+2,{q}*{p})',
 'hold_deleted':f'={q}*{p}'}
Q=[0,1,4,5,6,10,11]
P=[0,11.5,12,12.25,12.5,13,15]
extra=sys.argv[1:]==["--extra"]
assert extra or not sys.argv[1:]
if extra:Q,P=[11],[13.5]
office=shutil.which('soffice') or shutil.which('libreoffice') or '/Applications/LibreOffice.app/Contents/MacOS/soffice'
print(openpyxl.__version__,subprocess.check_output([office,'--version'],text=True).strip(),flush=True)
with tempfile.TemporaryDirectory() as td,zipfile.ZipFile(root/'../../agents/workbook-audit.zip') as z:
 d=Path(td).resolve()
 out=d/'out'
 out.mkdir()
 raw=z.read('02-valid.xlsx')
 records=[]
 for qty in Q:
    paths=[]
    for price in P:
        for name,formula in cases.items():
            b=openpyxl.load_workbook(io.BytesIO(raw))
            b['Orders']['B2']=qty
            b['Rates']['B2']=price
            b['Summary']['B2']=formula
            if name=='hold_deleted':b['Notes']['B2']=None
            f=d/f'{name}-{qty}-{price}.xlsx'
            b.save(f)
            paths.append(f)
    subprocess.run([office,'-env:UserInstallation='+(d/'profile').as_uri(),'--headless','--convert-to','xlsx','--outdir',str(out),*map(str,paths)],capture_output=True,timeout=240,check=True)
    for (price,name),f in zip([(v,n) for v in P for n in cases],paths):
        reloaded=openpyxl.load_workbook(out/f.name,data_only=True)
        assert reloaded['Orders']['B2'].value==qty and reloaded['Rates']['B2'].value==price
        n=reloaded['Summary']['B2'].value
        assert isinstance(n,(int,float))
        text=openpyxl.load_workbook(out/f.name)['Summary']['B2'].value
        records.append([name,qty,price,qty*price,n,reloaded['Notes']['B2'].value,text])
    print('completed',qty,len(records),flush=True)
 with (root/('extra.csv' if extra else 'readings.csv')).open('w',newline='') as h:
    w=csv.writer(h)
    w.writerow(['case','qty','price','expected','observed','flag','expression_without_leading_equals'])
    for row in records:w.writerow(row[:-1]+[str(row[-1]).removeprefix('=')])
