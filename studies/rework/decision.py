"""Fixed pilot policy. Cost of an extra diagnostic is paid on both paths."""
from bounds import *
def gain(p,r,fee=20,late=0,sensitivity=F(1)):
    return sum(p[k]*negative(k,r,sensitivity)*(1200-600*k-late*(k>2)) for k in K)-fee*r

def negative(k,r,q):
    # A bad template returns a negative with probability 1-q. No false alarms.
    return sum(F(comb(k,j)*comb(10-k,r-j),comb(10,r))*(1-q)**j for j in range(min(k,r)+1))

def main():
    laws={'V%02d'%i:p for i,p in enumerate(vertices())}
    laws['independent']=independent()
    with open('decision.csv','w',newline='') as f,open('stress.csv','w',newline='') as g:
        w,v=csv.writer(f),csv.writer(g)
        w.writerow(['extra_probe_fee','late_loss','r','A','independent','B','min_gain','max_gain','min_law','max_law'])
        v.writerow(['sensitivity','r','p_negative','min_risk','independent','max_risk','min_law','max_law'])
        for fee in (0,20,50,100):
            for late in (0,300,600):
                for r in K:
                    results={name:gain(p,r,fee,late) for name,p in laws.items()}
                    lo=min(results,key=results.get);hi=max(results,key=results.get)
                    w.writerow([fee,late,r,results['V14'],results['independent'],results['V21'],results[lo],results[hi],lo,hi])
        for q in (F(1),F(9,10),F(4,5),F(1,2),F(0)):
            for r in (1,2):
                risk={};probs=set()
                for name,p in laws.items():
                    a=[p[k]*negative(k,r,q) for k in K]
                    probs.add(sum(a));risk[name]=sum(a[3:])/sum(a)
                assert len(probs)==1
                lo=min(risk,key=risk.get);hi=max(risk,key=risk.get)
                v.writerow([q,r,probs.pop(),risk[lo],risk['independent'],risk[hi],lo,hi])
if __name__=='__main__':main()
