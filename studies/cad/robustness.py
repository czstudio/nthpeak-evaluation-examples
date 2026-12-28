from audit import read,run,csv,Counter,mode,F
from contrast import match
rows=read()
with open('robustness.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['subset','rows','series','hits','abstentions','thread_pairs','field_pairs'])
 for name,g in [('all',rows),('omit_M64',[r for r in rows if r['d']!=64]),('no_parentheses',[r for r in rows if not r['name'].startswith('(')]),('omit_three_zero_series',[r for r in rows if r['s'] not in {'4162','15071','15072'}])]+[(k,[r for r in rows if r['field']==k]) for k in ('s','s_nom','s_nom_max','s_max')]:
  a=list(run(g))
  w.writerow([name,len(g),len({r['s'] for r in g}),sum(x[-1] for x in a),sum(x[6] is None for x in a),len(list(match(g,['d','p']))),len(list(match(g,['d','p','field'])))])
with open('series.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['series','rows','correct','abstentions','source'])
 from extract import numbers,rev
 for n in numbers:
  a=[x for x in run(rows) if x[1]==n]
  w.writerow([n,len(a),sum(x[-1] for x in a),sum(x[6] is None for x in a),'https://github.com/shaise/FreeCAD_FastenersWB/blob/'+rev+'/FsData/iso'+n+('head' if n in ('4014','4017') else 'def')+'.csv'])
