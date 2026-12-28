"""Audit captured Django outcomes without installing Django. Python 3.10+."""
from pathlib import Path
import csv,json,itertools,math,collections
root=Path(__file__).resolve().parent
def load(f):
 with (root/f).open(newline='') as stream:return list(csv.DictReader(stream))
suite=load('suite.csv')
controls={'base','maintainer','discussion_control','followup'}
models=[s['revision'] for s in suite if s['revision'] not in controls]
assert len(models)==len(set(models))==11 and len(suite)==15
obs=load('orm.csv')
modes=['none','empty_ids','absent','present']
forms=['where','column','case','together']
cells=list(itertools.product(modes,forms))
records={(r['revision'],r['inner_query'],r['placement']):r for r in obs}
assert len(records)==len(obs)==240
def outcome(name,cell):
 m,p=cell
 r=records[name,m,p]
 truth=[m!='present',True]
 words=['free' if b else 'busy' for b in truth]
 expected={'where':[1] if truth[0] else [],'column':[[i,b] for i,b in enumerate(truth,1)],
 'case':[[i,w] for i,w in enumerate(words,1)],'together':[[i,b,w] for i,(b,w) in enumerate(zip(truth,words),1)]}[p]
 assert json.loads(r['expected'])==expected
 passed=not r['error'] and json.loads(r['result'])==expected
 assert passed==(r['pass']=='1')
 return 'ok' if passed else 'error' if r['error'] else 'wrong'
for s in suite:
 n=s['revision']
 for c in cells:outcome(n,c)
 assert (s['extended_module_ok']=='1')==all(s[k]=='ok' for k in ['original_where','next_django_test','our_case_test'])
 if n in models:
  assert s['original_module_ok']=='1'
  assert (s['next_django_test']=='ok')==(outcome(n,('none','column'))=='ok')
  assert (s['our_case_test']=='ok')==(outcome(n,('none','together'))=='ok')
fail=[{n for n in models if outcome(n,c)!='ok'} for c in cells]
affected=set.union(*fail)
assert len(affected)==5
print('rows, model-only rows, affected patches:',len(obs),len(models)*16,len(affected))
print('model outcomes',dict(collections.Counter(outcome(n,c) for n in models for c in cells)))
print('cell coverage',list(map(len,fail)))
print('k,subsets,none_detected,three_detected,all_five_detected')
for k in range(17):
 hist=collections.Counter(len(set().union(*(fail[j] for j in group))) for group in itertools.combinations(range(16),k))
 assert sum(hist.values())==math.comb(16,k)
 assert hist[0]==math.comb(10,k) and hist[5]==math.comb(16,k)-math.comb(12,k)
 print(k,math.comb(16,k),hist[0],hist[3],hist[5],sep=',')
