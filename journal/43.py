print('engineering_weight A B A_minus_B')
for w in (.5,.7,.8,.9,1):
    a,b = w*.9+(1-w)*.3,w*.8+(1-w)*.7
    print(w,round(a,3),round(b,3),round(a-b,3))
