import csv
from decimal import Decimal as D
with open('answers.csv','w',newline='',encoding='utf-8') as f,open('grading.csv','w',newline='',encoding='utf-8') as g:
    w=csv.writer(f,lineterminator="\n"); v=csv.writer(g,lineterminator="\n")
    w.writerow(['token','unit','gold','ignore_unit','round_first','float_difference'])
    v.writerow(['unit','rule','false_accept','false_reject','total'])
    for u,m in [('mol/L',1000),('mmol/L',1),('µmol/L',D('.001')),('μmol/L',D('.001'))]:
        rows=[]
        for i in range(247000,253001,25):
            x=D(i)/1000000
            token=str(x/m)
            y=D(token)*m
            ok=lambda z: abs(z-D('.250'))<=D('.002')
            flags=list(map(int,[ok(y),ok(D(token)),ok(y.quantize(D('.001'))),abs(float(token)*float(m)-.25)<=.002]))
            w.writerow([token,u]+flags); rows.append(flags)
        for j,r in enumerate(['ignore_unit','round_first','float_difference'],1):
            v.writerow([u,r,sum(a[j]>a[0] for a in rows),sum(a[j]<a[0] for a in rows),len(rows)])
