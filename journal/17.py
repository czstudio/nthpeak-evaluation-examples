old = ['Harbor','Quarry']
new = ['Harbor','Market','Quarry']
def migrate(version,value):
    if type(version) is not int: raise ValueError()
    if version == 2 and value in new: return (2,value)
    if version == 1 and type(value) is int and 0<=value<len(old):
        return (2,old[value])
    raise ValueError('unknown save')
for record in [(1,1),(2,'Market'),(1,-1),(3,1)]:
    try:
        out = migrate(*record)
        print(record,out,migrate(*out)==out)
    except ValueError: print(record,'reject')
