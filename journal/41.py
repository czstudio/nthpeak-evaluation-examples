print('perfect_selector_fraction success_probability')
a,b = .3067,.4112
for pick in (0,.25,.5,.75,1):
    print(pick,round(a+pick*(b-a),5))
print('independent equal-rate model',round(1-(1-a)**3,5))
