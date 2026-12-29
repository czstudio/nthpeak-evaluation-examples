"""Enumerate joint outcomes using transition margins for each condition."""
import csv
def bounds(a,b,c,d,n,monotone):
    # a,b = passes early,late without fixture. c,d = same with fixture.
    rows=[]
    for lost in range(1 if monotone else min(a,n-b)+1):
        for lost_f in range(1 if monotone else min(c,n-d)+1):
            x=b-a+lost;y=d-c+lost_f
            for overlap in range(max(0,x+y-n),min(x,y)+1):
                rows.append((lost,lost_f,x,y,overlap,y-overlap,x-overlap))
    return rows
def witness(early,late,loss,gained,n):
    other=sorted(set(range(n))-gained)
    kept=set(other[:early-loss]);dropped=set(other[early-loss:early])
    assert len(kept|gained)==late and len(dropped)==loss
    return kept|dropped,kept|gained
def main():
    with open('gain_bounds.csv','w',newline='') as f, open('witness.csv','w',newline='') as g:
        w=csv.writer(f,lineterminator='\n');v=csv.writer(g,lineterminator='\n')
        w.writerow(['max_losses_per_arm','min_fixture_only_gain','max_fixture_only_gain','min_fresh_only_gain','max_fresh_only_gain'])
        v.writerow(['case','task','fresh30','fresh60','fixture30','fixture60'])
        rows=bounds(30,35,32,55,100,False)
        for cap in range(33):
            eligible=[r for r in rows if max(r[:2])<=cap]
            w.writerow([cap,min(r[5] for r in eligible),max(r[5] for r in eligible),min(r[6] for r in eligible),max(r[6] for r in eligible)])
            if cap in [0,5,18,32]:
                for fn in (min,max):
                    l,k,x,y,t,_,_=fn(eligible,key=lambda r:r[5])
                    left=set(range(x));right=set(range(t))|set(range(x,x+y-t))
                    groups=(*witness(30,35,l,left,100),*witness(32,55,k,right,100))
                    for i in range(100):v.writerow([f'{cap}-{fn.__name__}',i+1,*[int(i in s) for s in groups]])
    print(len(rows),'feasible summaries, not equally likely')
if __name__=='__main__':main()
