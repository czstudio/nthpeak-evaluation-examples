print('minimum repos issues micro_pp macro_pp')
import csv
from pathlib import Path
rows = list(csv.DictReader(Path(__file__).with_name('by-repo.csv').open()))
for floor in (1,2,3,5,10,20,30,50):
    subset = [r for r in rows if int(r['n'])>=floor]
    def gap(r):
        return int(r['minimax-2-5-high'])-int(r['gemini-3-flash-high'])
    n = sum(int(r['n']) for r in subset)
    micro = sum(map(gap,subset))/n
    macro = sum(gap(r)/int(r['n']) for r in subset)/len(subset)
    print(floor,len(subset),n,round(100*micro,3),round(100*macro,3))
