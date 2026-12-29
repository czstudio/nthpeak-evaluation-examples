"""Synthetic file inventory. No real permissions inferred."""
from itertools import product
import csv
def scenario(bits):
    voice,locale,theme,debug,archive,mirror=bits
    deps={'logic':[],'build':['logic','scene'],'scene':['texture'],'texture':['font'],'font':['texture']}
    if voice:deps['scene'].append('audio')
    if locale:deps['logic'].append('alternate_font')
    if theme:deps['texture'].append('theme_image')
    if debug:deps['logic'].append('source_map')
    if archive:deps['build'].append('unused_demo')
    if mirror:deps['logic'].append('font')
    return deps
def walk(d):
    seen=set();pending=['build']
    while pending:
        node=pending.pop()
        if node not in seen:seen.add(node);pending.extend(d.get(node,[]))
    return seen
def main():
    allowed={'build','logic','scene','texture','source_map'}
    with open('packages.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow('voice locale theme debug archive mirror shallow_missing complete_missing after_font'.split())
        for bits in product((0,1),repeat=6):
            d=scenario(bits);shallow={'build','logic','scene'}|set(d['scene'])|set(d.get('logic',[]))|set(d['build'])
            w.writerow([*bits,*[' '.join(sorted(s-allowed)) for s in [shallow,walk(d),walk(d)-{'font'}]]])
if __name__=='__main__':main()
