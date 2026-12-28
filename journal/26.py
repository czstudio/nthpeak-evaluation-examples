from fractions import Fraction as F
for angle in (60,120):
    for segment,r in [('radius',12),('diameter',6)]:
        print(angle,segment,'r =',r,'area =',F(angle*r*r,360),'times pi')
