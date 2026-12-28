"""Independent rational-arithmetic model of all 882 outcomes; no spreadsheet engine."""
from fractions import Fraction as F
import math,csv,itertools
from collections import defaultdict
from pathlib import Path
def half(x):return math.floor(x+F(1,2))
def model(q,p):
 t=q*p
 return dict(product=t,reversed=t,hold_deleted=t,fixed=60,frozen_price=q*12,frozen_qty=5*p,
 linear=t-(q-5)*(p-12),round_price=q*half(p),round_total=half(t),truncate=int(t),
 min_one=t if q else p,cap_ten=t-max(0,q-10)*p,min_price=t+q*max(0,12-p),
 cap_price=t-q*max(0,p-13),discount=t if q<10 else F(9,10)*t,
 zero_fallback=t if p else 12*q,both_up=t-max(q-5,0)*max(p-12,0),
 small_order=t+2*(0<q<5))
grid={(q,p):model(q,p) for q in (0,1,4,5,6,10,11) for p in map(F,('0','11.5','12','12.25','12.5','13','15'))}
seen=set()
with (Path(__file__).parent/'readings.csv').open() as h:
 for r in csv.DictReader(h):
    x=int(r['qty']),F(r['price'])
    name=r['case']
    assert (x,name) not in seen
    seen.add((x,name))
    assert abs(F(r['observed'])-grid[x][name])<=F(1,10**7)
    assert r['flag']==('' if name=='hold_deleted' else 'Hold')
assert len(seen)==882
del grid[5,12]
hits={x:{n for n,v in m.items() if v!=m['product']} for x,m in grid.items()}
witness=['min_one','zero_fallback','cap_price','round_total']
pools=[[x for x in grid if t in hits[x]] for t in witness]
assert sum(map(len,pools))==len(set().union(*pools))
print('disjoint supports',list(map(len,pools)))
wins=[g for g in itertools.product(*pools) if len(set.union(*(hits[x] for x in g)))==15]
print('full covers',len(wins))
assert len(wins)==444
def distinct(g,mode):
 d=defaultdict(list)
 for n in model(5,12):
    sig=tuple(n in hits[x] if mode=='binary' else grid[x][n] for x in g)
    d[sig].append(n)
 return len(d),[v for v in d.values() if len(v)>1]
for mode in ('binary','numeric'):
 print(mode,'all',distinct(grid,mode))
 print(mode,'first',distinct(wins[0],mode))
 print(mode,'range',min(distinct(g,mode)[0] for g in wins),max(distinct(g,mode)[0] for g in wins))
print('chosen',wins[0])
for x in wins[0]:print(x,sorted(hits[x]))
for x in [(6,12),(5,13),(6,13)]:print(x,sorted(hits[x]))
best=max(wins,key=lambda g:(distinct(g,'numeric')[0],distinct(g,'binary')[0]))
print('diagnostic',best,distinct(best,'numeric'),distinct(best,'binary'))
for x in best:print(x,sorted(hits[x]))
print('max signatures',sum(distinct(g,'numeric')[0]==16 for g in wins))
extra=(11,F('13.5'))
actual={}
with (Path(__file__).parent/'extra.csv').open() as h:
 for r in csv.DictReader(h):
    assert (int(r['qty']),F(r['price']))==extra and r['case'] not in actual
    actual[r['case']]=F(r['observed'])
    assert r['flag']==('' if r['case']=='hold_deleted' else 'Hold')
assert actual==model(*extra)
hits[extra]={n for n,v in actual.items() if v!=actual['product']}
print('extra',len(hits[extra]),sorted(hits[extra]))
for size in (1,2,3):
 gs=list(itertools.combinations(hits,size))
 print('expanded',size,len(gs),sum(len(set.union(*(hits[x] for x in g)))==15 for g in gs))
assert len(hits[0,F('11.5')]|hits[1,0]|hits[extra])==15
print('quantity only',sorted(set.union(*(h for x,h in hits.items() if x[1]==12))))
