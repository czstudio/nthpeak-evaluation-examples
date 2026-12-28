"""Analytic expectation over independent column permutations, no random seeds."""
from replay import agents,sample,domains,F,write,pct
rows=[]
for agent in agents:
    for group in ('domain','global'):
        for linked in (True,False):
            totals=[F(0)]*5
            for d in domains[:3] if group=='domain' else ['all']:
                data=sample(d,agent);n=len(data)
                remain=F(n)
                for j in range(5):
                    if linked:
                        remain=F(sum(m%(1<<j)==0 for m in data))
                    elif j:
                        remain*=F(sum(1-(m>>(j-1)&1) for m in data),n)
                    totals[j]+=remain
            runs=sum(totals[:4]);passes=totals[0]-totals[4]
            rows.append([agent,group,'linked' if linked else 'shuffled',*[round(float(x),6) for x in [*totals,runs,passes]],pct(passes/runs),pct(passes/totals[0])])
write('shuffle','agent grouping mode start after1 after2 after3 after4 runs passes ratio_pct completion_pct',rows)
