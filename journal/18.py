from decimal import Decimal as D
scale = {'mol/L':D(1000),'mmol/L':D(1),'µmol/L':D('.001')}
for s,u in [('252','µmol/L'),('252.001','µmol/L'),
            ('NaN','mmol/L'),('.250','mol/L')]:
    x = D(s)*scale[u.replace('μ','µ')]
    print(s,u,x.is_finite() and abs(x-D('.250'))<=D('.002'))
