print('q p target [constant, fixed_price, product, additive]')
for q,price in [(5,12),(6,12),(5,13),(6,13)]:
    target = q*price
    print(q,price,target,[v==target for v in
          (60,12*q,q*price,(q-5)*12+5*price)])
