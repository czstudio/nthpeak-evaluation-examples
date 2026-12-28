"""Check tables against explicit binary template assignments. No imports from model."""
import csv
from itertools import product
from fractions import Fraction as F
from math import comb
from collections import Counter,defaultdict

def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
laws={r['law']:[F(r[str(i)]) for i in range(11)] for r in read('laws')}
assert len(laws)==24
totals=defaultdict(Counter)
for name,w in laws.items():
    patterns=Counter()
    assert sum(w)==1 and min(w)>=0
    for seq in product((0,1),repeat=10):
        k=sum(seq)
        if not w[k]:continue
        prob=w[k]/comb(10,k)
        patterns[seq[:2]]+=prob
        for r in range(11):
            if any(seq[:r]):break
            totals[name,r][k]+=prob
    assert patterns=={(0,0):F(16,25),(0,1):F(4,25),(1,0):F(4,25),(1,1):F(1,25)}
    for k in range(11):
        assert k*(k-2)<=80*(k>=3)
        assert k*(k-1)>=6*(k>=3)
for row in read('bounds'):
    r,l=int(row['clean_templates']),int(row['limit'])
    rates={}
    for name in laws:
        v=totals[name,r]
        if sum(v.values()):rates[name]=sum(n for i,n in v.items() if i>l)/sum(v.values())
    assert rates['independent']==F(row['independent'])
    assert min(rates.values())==F(row['min_risk']) and max(rates.values())==F(row['max_risk'])
for row in read('decision'):
    fee,late,r=map(int,[row['extra_probe_fee'],row['late_loss'],row['r']])
    gains={}
    for name in laws:
        v=totals[name,r]
        cost=fee*r+10000*(1-sum(v.values()))+sum(n*(8800+600*i+late*(i>=3)) for i,n in v.items())
        gains[name]=10000-cost
    for label,key in [('A','V14'),('B','V21'),('independent','independent')]:assert F(row[label])==gains[key]
    assert min(gains.values())==F(row['min_gain']) and max(gains.values())==F(row['max_gain'])
for row in read('stress'):
    r,q=int(row['r']),F(row['sensitivity'])
    rates=[]
    for name,w in laws.items():
        post=Counter()
        for seq in product((0,1),repeat=10):
            k=sum(seq)
            if w[k]:post[k]+=w[k]*(1-q)**sum(seq[:r])/comb(10,k)
        assert sum(post.values())==F(row['p_negative'])
        rates.append(sum(n for k,n in post.items() if k>2)/sum(post.values()))
    assert min(rates)==F(row['min_risk']) and max(rates)==F(row['max_risk'])
print('All 1,024 template assignments checked per law, 55 risk bounds, 132 decisions, 10 detection settings')
for row in read('early'):
    cap=int(row['cap'])
    results={}
    for name,w in laws.items():
        saving=F(0)
        for seq in product((0,1),repeat=10):
            k=sum(seq)
            if not w[k]:continue
            attempts=0
            value=1200-600*k
            for bad in seq[:cap]:
                attempts+=1
                if bad:
                    value=0
                    break
            saving+=(value-20*attempts)*w[k]/comb(10,k)
        results[name]=saving
    assert min(results.values())==F(row['min_gain']) and max(results.values())==F(row['max_gain'])
    assert [results[x] for x in ('V14','independent','V21')]==[F(row[x]) for x in ('A','independent','B')]
print('All 11 stopping caps checked by explicit probes')
for row in read('alternatives'):
    r=int(row['r'])
    name=row['law']
    p=laws.get({'A':'V14','B':'V21'}.get(name,name))
    if name=='common_shock':p=[(9*x+F(4,5)*(k==0)+F(1,5)*(k==10))/10 for k,x in enumerate(laws['independent'])]
    prob=over=benefit=pair=F(0)
    for seq in product((0,1),repeat=10):
        k=sum(seq)
        if not p[k]:continue
        mass=p[k]/comb(10,k)
        pair+=mass*(seq[0]*seq[1])
        design=row['design']
        trial=sorted(seq) if design=='curated' else seq
        clean=F(1,5)**sum(trial[:r]) if design=='sensitivity80' else int(not any(trial[:r]))
        prob+=mass*clean
        over+=mass*clean*(k>=3)
        benefit+=mass*clean*(1200-600*k)
    assert [pair,prob,over/prob,benefit-20*r]==[F(row[key]) for key in ['pair_bad','p_clean','risk_after_clean','expected_gain']]
print('Alternative sampling, detection and common shocks match explicit assignments')
