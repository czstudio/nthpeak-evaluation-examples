from math import comb
for minutes in (30,45,60):
    limit = 15*60//minutes
    risk = sum(comb(100,j)*.2**j*.8**(100-j)
               for j in range(limit+1,101))
    print(minutes, 'break-even items',limit,
          'P(buy > build)', round(risk,4))
