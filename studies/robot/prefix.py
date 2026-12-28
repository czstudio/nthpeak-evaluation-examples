from windows import load,sys,zipfile,csv
with zipfile.ZipFile(sys.argv[1] if len(sys.argv)>1 else 'windows.zip') as z:
 a={t:load(z,t)[1] for t in range(1,6)}
 assert a[2]==a[3] and a[4]==a[5][47*15:]
 assert [i for i,(x,y) in enumerate(zip(a[2],a[5])) if x!=y]==[551,552,553,554]
 with open('prefix.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['samples','distinct','lp5_matched','lp5_unmatched'])
  for k in range(1,16):
   v={t:[tuple(x[i:i+k]) for i in range(0,len(x),15)] for t,x in a.items()}
   other={r for t in range(1,5) for r in v[t]}
   unmatched=[j+1 for j,r in enumerate(v[5]) if r not in other]
   w.writerow([k,len(other|set(v[5])),164-len(unmatched),' '.join(map(str,unmatched))])
