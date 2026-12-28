from math import ceil
for cap in (3,5,10,20):
    print(cap,'thread cap. Affected runs:',
          ceil(153/cap),'to',min(153,101),'runs')
