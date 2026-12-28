print('life horizon savings_USD')
for lifetime in [6,8,9,12]:
    for horizon in [9,12,24]:
        builds = (horizon+lifetime-1)//lifetime
        print(lifetime,horizon,3000*horizon-
              (12000*builds+1600*horizon))
