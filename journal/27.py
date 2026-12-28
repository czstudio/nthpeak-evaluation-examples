from math import log
for end in (19,20,21):
    t = 360*log(2)/log(80/end)
    print(end,round(t,2),'seconds')
