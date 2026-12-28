deps = {'build':['logic','scene'],'scene':['texture','audio'],
        'texture':['font'],'logic':[]}
def walk(node):
    return {node}.union(*(walk(c) for c in deps.get(node,[])))
approved = {'build','logic','scene','texture'}
print(sorted(walk('build')-approved))
deps['scene'] = ['texture']
print(sorted(walk('build')-approved))
