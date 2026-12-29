"""A separate eight-slot teaching loader. It accepts the supplied simple records only."""
import sys,json
def load(record,table):
 if record['schema']==1:
  return dict(schema=2,checkpoint=table[record['slot']],lives=record['lives'])
 return dict(record)
if __name__=='__main__':
 tasks=json.load(sys.stdin)
 results=[]
 for table,old in tasks:
  new=load(old,table)
  again=load(json.loads(json.dumps(new)),table)
  results.append([new,again])
 json.dump(results,sys.stdout)
