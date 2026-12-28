"""Bounds for auditing a partially recovered list of omissions."""
from fractions import Fraction as F
import csv
rows=[list(map(int,r[:6])) for r in list(csv.reader(open('tables.csv')))[1:]]
with open('recovery.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['missing','worst_gain_100','best_gain_100','tables_guaranteeing_positive_gain'])
 for m in range(201):
    low=[100*(F(u-m,u+c-m)-F(o,o+b)) for _,o,u,_,b,c in rows]
    high=[100*(F(u,u+c-m)-F(o,o+b)) for _,o,u,_,b,c in rows]
    w.writerow([m,min(low),max(high),sum(x>0 for x in low)])
    if m in [0,50,75,100] or (m and last!=sum(x>0 for x in low)):print(m,float(min(low)),float(max(high)),sum(x>0 for x in low))
    last=sum(x>0 for x in low)
