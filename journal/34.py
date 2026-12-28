from statistics import stdev,pstdev
for repeat in (1,2,10,100):
    x = [2,4,6]*repeat
    print(len(x),round(pstdev(x),5),round(stdev(x),5))
