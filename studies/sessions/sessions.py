"""A session-specific fault and independent per-run faults, one percent per run."""
from fractions import Fraction as F
import csv
def miss(boots,runs,q):
    # A bad boot fails every run. Residual faults occur only on good boots.
    p=(F(1,100)-q)/(1-q)
    return (1-q)**boots*(1-p)**runs
def main():
    with open('sessions.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['boots','runs','iid_detect','split_detect','session_detect','session_upper_95'])
        for b in (1,3,10,30,60,100,150,300):
            w.writerow([b,300,*[f'{float(1-miss(b,300,q)):.10f}' for q in (0,F(1,200),F(1,100))],f'{1-.05**(1/b):.10f}'])
    with open('budget.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['boot_basis_points','boots','runs','detection','regret','best','robust'])
        choices=range(1,52)
        scores={i:{b:1-miss(b,360-6*b,F(i,10000)) for b in choices} for i in range(101)}
        regret={i:{b:max(s.values())-v for b,v in s.items()} for i,s in scores.items()}
        worst={b:max(r[b] for r in regret.values()) for b in choices}
        for i,s in scores.items():
            for b,v in s.items():w.writerow([i,b,360-6*b,f'{float(v):.12f}',f'{float(regret[i][b]):.12f}',int(not regret[i][b]),int(worst[b]==min(worst.values()))])
        print('robust',min(worst,key=worst.get),float(min(worst.values())))
        print('switch',[(i,max(s,key=s.get)) for i,s in scores.items() if i==0 or max(s,key=s.get)!=max(scores[i-1],key=scores[i-1].get)])
if __name__=='__main__':main()
