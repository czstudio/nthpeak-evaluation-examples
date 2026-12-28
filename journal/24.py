for loss_cost in (.5,1,2,5):
    for gains,losses in [(2,2),(0,0)]:
        print(loss_cost,gains,losses,'net value',
              gains-loss_cost*losses)
