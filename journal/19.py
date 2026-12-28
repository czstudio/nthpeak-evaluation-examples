from decimal import Decimal as D
for pitch in ['78','80']:
    for dia in ['6.6','6.8']:
        minimum = D(pitch)+D(dia)+2*D('6')
        print(pitch,dia,'minimum width',minimum,
              '100 mm slack per side',(100-minimum)/2)
