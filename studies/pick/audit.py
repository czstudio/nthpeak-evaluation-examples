"""Construct difficulty-compatible witnesses and check a selector with a second formula."""
from recover import read,write,F,val
from math import comb
def witness(sizes,passes,two,three):
    for te in range(min(three,passes[0]//3)+1):
        for tm in range(min(three-te,passes[1]//3)+1):
            ts=(te,tm,three-te-tm)
            low=[max(0,s-n-2*t) for n,s,t in zip(sizes,passes,ts)]
            high=[(s-3*t)//2 for s,t in zip(passes,ts)]
            if any(a>b for a,b in zip(low,high)) or not sum(low)<=two<=sum(high):continue
            left=two-sum(low)
            result=[]
            for n,s,t,a,b in zip(sizes,passes,ts,low,high):
                x=min(a+left,b);left-=x-a
                y=s-2*x-3*t
                result.extend([n-y-x-t,y,x,t])
            return result
def second(j,t,f):
    # Probability of selecting each valid candidate, summed over valid candidates.
    a,b=[t]*(j-1)+[f]*(3-j)
    return j*(t*((1-a)*(1-b)+(a*(1-b)+b*(1-a))/2+a*b/3)+(1-t)*(1-a)*(1-b)/3)
def main():
    models={r['model']:r for r in read('margins')}
    ws=[]
    for h in read('histograms'):
        m=models[h['model']]
        if m['difficulty_check']!='match':continue
        s=[int(m[k]) for k in ('easy','medium','hard')]
        nums=[int(h[k]) for k in ('zero','one','two','three')]
        w=witness([129,159,50],s,*nums[2:])
        if w is None:continue
        assert min(w)>=0 and [sum(w[j::4]) for j in range(4)]==nums
        for j in range(3):
            a=w[j*4:j*4+4]
            assert sum(a)==[129,159,50][j] and sum(i*v for i,v in enumerate(a))==s[j]
        assert val(sum(v*(1-F(comb(3-j,2),3)) for j,v in enumerate(nums)))==float(h['one_check'])
        ws.append([m['model'],nums[3],*w])
    write('witness','model triple e0 e1 e2 e3 m0 m1 m2 m3 h0 h1 h2 h3',ws)
    for r in read('selectors'):
        t=F(int(r['sensitivity_pct']),100);f=F(int(r['false_positive_pct']),100)
        for j,k in [(1,'single_hit'),(2,'double_hit')]:
            assert val(second(j,t,f))==float(r[k])
if __name__=='__main__':main()
