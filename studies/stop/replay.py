"""Replay all global orderings of archived trial columns. No simulator calls."""
import csv
from fractions import Fraction as F
from itertools import permutations
from statistics import mean
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def write(name,head,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)
def pct(x):return round(100*float(x),6)
agents=['sonnet','gpt41','o4mini']
domains=['airline','retail','telecom','all']
def sample(domain,agent):
    return [int(r[agent]) for r in read('patterns') if domain in ('all',r['domain']) for _ in range(int(r['tasks']))]
def score(mask,order):
    seq=[(mask>>i)&1 for i in order]
    return seq.index(1)+1 if 1 in seq else len(seq)
def main():
    details=[];summaries=[]
    for domain in domains:
        for agent in agents:
            masks=sample(domain,agent)
            n=len(masks)
            for cap in range(1,5):
                results=[]
                for order in permutations(range(4),cap):
                    freq=[0]*(cap+1)
                    for m in masks:
                        t=score(m,order)
                        freq[t if (m>>order[t-1])&1 else 0]+=1
                    passes=n-freq[0]
                    runs=cap*freq[0]+sum(j*f for j,f in enumerate(freq))
                    macro=sum(F(freq[j],j) for j in range(1,cap+1))/n
                    row=[runs,passes,F(freq[1],n),F(passes,runs),macro,F(passes,n)]
                    results.append(row)
                    details.append([domain,agent,cap,'p'+''.join(map(str,order)),n,*freq,*([0]*(4-cap)),runs,passes,*map(pct,row[2:])])
                runs,passed,first,pooled,macro,done=map(mean,zip(*results))
                summaries.append([domain,agent,cap,n,len(results),sum(r[0] for r in results),sum(r[1] for r in results),*map(pct,[first,passed/runs,pooled,macro,done,1-runs/(n*cap),min(r[3] for r in results),max(r[3] for r in results)])])
    write('orders','domain agent cap order n never at1 at2 at3 at4 runs passes first pooled macro done',details)
    write('summary','domain agent cap n orders runs passes first stacked mean_pooled macro done saved min_pooled max_pooled',summaries)
if __name__=='__main__':main()
