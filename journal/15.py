print('tests lower_bound independence upper_bound')
for tests in (2,5,10,20,40):
    p = .872
    print(tests, 'lower',round(max(0,1-tests*(1-p)),4),
          'independent',round(p**tests,4),'upper',p)
