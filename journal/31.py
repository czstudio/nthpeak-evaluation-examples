print('rho events effective_frames')
for rho in (0,.1,.5,1):
    for events,frames in [(1,1000),(10,100)]:
        eff = events*frames/(1+(frames-1)*rho)
        print(rho,events,round(eff,2))
