from decimal import Decimal as D,localcontext
import csv
with localcontext() as ctx,open('intervals.csv','w',newline='',encoding='utf-8') as f:
    ctx.prec=50
    w=csv.writer(f,lineterminator="\n")
    w.writerow(['display_step','inf_seconds','sup_seconds','width_seconds','integer_min','integer_max'])
    for step in map(D,['0.01','0.1','0.5','1','2','5','10']):
        half=step/2
        def time(d):return 360*D(2).ln()/((80+d)/(20-d)).ln()
        lo,hi=time(half),time(-half)
        w.writerow([step,*(format(x,'.6f') for x in (lo,hi,hi-lo)),int(lo)+1,int(hi)])
