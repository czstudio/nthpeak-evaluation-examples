"""Collect independent before/after logs in separate interpreter processes."""
from pathlib import Path
import json,subprocess,sys,tempfile
from replay import saved,trace,write
if __name__=='__main__':
 if len(sys.argv)>1:
  path=Path(sys.argv[1]);payload=path.read_text()
  print(json.dumps(trace(payload,sys.argv[2])))
 else:
  logs=[]
  with tempfile.TemporaryDirectory() as tmp:
   path=Path(tmp)/'state.json'
   for m,label in [(15,'control'),(30,'swap_A_E'),(0,'lost_all'),(255,'lock_all')]:
    path.write_text(saved(m))
    for order in ['ABCDEFGH','EABCDFGH','AAAAEEEE','BCDFGHAE']:
     out=json.loads(subprocess.check_output([sys.executable,'-B',__file__,str(path),order]))
     assert out==trace(saved(m),order)
     logs.append([label,order,*out])
  write('restart','case visits t1 t2 t3 t4 t5 t6 t7 t8',logs)
