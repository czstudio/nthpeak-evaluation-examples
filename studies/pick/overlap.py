"""Paired resampling noise for coverage counts, conditional on hypothetical overlap."""
from recover import read,write,val
from math import sqrt
g,k=map(lambda r:int(r['tasks_covered']),read('margins')[:2])
n=338
rows=[]
for both in range(max(0,g+k-n),min(g,k)+1):
    discord=g+k-2*both
    variance=discord-(k-g)**2/n
    rows.append([both,g-both,k-both,n-g-k+both,discord,val(sqrt(variance)),val(100*sqrt(variance)/n)])
write('overlap','both gemini_only kimi_only neither discordant bootstrap_sd_tasks bootstrap_sd_pp',rows)
