"""Exact extremes over binary flag counts conditional on a triplet's number of good files."""
from itertools import combinations,product
from recover import F,read,write,val,hist
from select_file import select,score
def area(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def vertices(j,t,f):
    states=list(product(range(j+1),range(4-j)))
    target=(j*t,(3-j)*f)
    for a,b,c in combinations(states,3):
        den=area(a,b,c)
        if not den:continue
        p=[F(area(target,b,c),den),F(area(a,target,c),den),F(area(a,b,target),den)]
        if min(p)<0:continue
        pts=(a,b,c)
        assert sum(p)==1 and all(sum(q*v[i] for q,v in zip(p,pts))==target[i] for i in [0,1])
        rate=sum(q*(F(x,x+y) if x+y else F(j,3)) for q,(x,y) in zip(p,pts))
        yield rate,' '.join(f'{x}/{y}={q}' for q,(x,y) in zip(p,pts) if q)
def main():
    margins=read('margins')[:2]
    groups=[list(hist(int(r['trial_passes']),int(r['tasks_covered']))) for r in margins]
    points=[];out=[]
    for level in range(50,101):
        t=F(level,100);f=1-t
        bounds=[]
        for j in [1,2]:
            v=list(vertices(j,t,f))
            lo,hi=min(v),max(v)
            points.append([level,j,str(lo[0]),str(hi[0]),lo[1],hi[1]])
            bounds.append((lo[0],hi[0]))
        for name,x,y in [('independent',select(1,t,f),select(2,t,f)),('shared_threshold',t-f+F(1,3)*(1-t+f),t-f+F(2,3)*(1-t+f)),('inversion',t,t),('all_couplings',None,None)]:
            rates=[(x,y)] if x is not None else list(product(*bounds))
            candidates=[]
            for a,b in rates:
                w=(0,a,b,1)
                for g in (groups[0][0],groups[0][-1]):
                    for k in (groups[1][0],groups[1][-1]):
                        candidates.append((score(k,w)-score(g,w),g[-1],k[-1],str(a),str(b)))
            l,h=min(candidates),max(candidates)
            out.append([level,name,val(l[0]),val(h[0]),*l[1:],*h[1:]])
    write('vertices','accuracy_pct good_files low high low_witness high_witness',points)
    write('dependence','accuracy_pct rule low high low_g3 low_k3 low_w1 low_w2 high_g3 high_k3 high_w1 high_w2',out)
if __name__=='__main__':main()
