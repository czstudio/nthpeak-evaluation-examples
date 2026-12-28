print('k mixed P(all_wrong|mixed) prompt_shared_mixed')
p,f = .01,.02
def mixed(q,k): return 1-q**k-(1-q)**k
for k in (2,4,8,16,32,64):
    observed = mixed(p+(1-p)*f,k)
    empty = (1-p)**k*mixed(f,k)
    shared = (1-f)*mixed(p,k)
    print(k,*[round(x,5) for x in (observed,empty/observed,shared)])
