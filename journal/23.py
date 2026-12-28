rates = {('fresh',30):.30,('fresh',60):.35,
         ('fixture',30):.32,('fixture',60):.55}
gains = [rates[k,60]-rates[k,30] for k in ('fresh','fixture')]
print('time gains',*[round(x,2) for x in gains])
print('interaction',round(gains[1]-gains[0],2))
