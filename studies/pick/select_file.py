"""Binary file flags. Choose uniformly among positives, fallback to uniform among all."""
from recover import read,write,F,val,hist
from itertools import product
def select(j,t,f):
    p=F()
    for flags in product((0,1),repeat=3):
        mass=F(1)
        for i,flag in enumerate(flags):
            q=t if i<j else f
            mass*=q if flag else 1-q
        p+=mass*(F(sum(flags[:j]),sum(flags)) if sum(flags) else F(j,3))
    return p
def score(h,w):
    return sum(n*v for n,v in zip(h,w))
def main():
    models=read('margins')
    groups=[list(hist(int(r['trial_passes']),int(r['tasks_covered']))) for r in models]
    out=[];gaps=[]
    for sensitivity in range(0,101,5):
        for false in range(0,101,5):
            w=[select(j,F(sensitivity,100),F(false,100)) for j in range(4)]
            ranges=[]
            for r,g in zip(models,groups):
                a,b=sorted([score(g[0],w),score(g[-1],w)])
                ranges.append((a,b))
                out.append([r['model'],sensitivity,false,*map(val,w[1:3]),val(a),val(b),val(100*a/338),val(100*b/338)])
            lo=ranges[1][0]-ranges[0][1];hi=ranges[1][1]-ranges[0][0]
            gaps.append([sensitivity,false,val(lo),val(hi),'Kimi' if lo>0 else 'Gemini' if hi<0 else 'unresolved'])
    write('selectors','model sensitivity_pct false_positive_pct single_hit double_hit low high pct_low pct_high',out)
    write('gaps','sensitivity_pct false_positive_pct kimi_minus_gemini_low high direction',gaps)
if __name__=='__main__':main()
