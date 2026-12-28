"""Run with Python 3.11, using a local upstream tree and previously inspected patches.
No shell from the benchmark is run. See README for the exact inputs and layout.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import textwrap, csv, json, os, re, shutil, subprocess, sys
here = Path(__file__).resolve().parent
data = Path(sys.argv[1]).resolve()
dest = Path(sys.argv[2]).resolve()
dest.mkdir(parents=True, exist_ok=True)
src = Path(sys.argv[3]).resolve() if len(sys.argv)>3 else data/'base'
assert (src/'django/db/models/expressions.py').is_file()
files = ['django/db/models/expressions.py','django/db/models/sql/where.py','django/db/models/sql/query.py']
variants=[('base',None),('maintainer',data/'maintainer.diff')]
for patch in sorted(data.glob('*/patch.diff')):
    rec=json.loads(patch.with_name('report.json').read_text())
    rec=rec.get("django__django-15382",rec)
    assert rec['resolved'] and rec['patch_successfully_applied']
    assert rec['tests_status']['FAIL_TO_PASS']['success']==['test_negated_empty_exists (expressions.tests.ExistsTests)']
    assert all(line[6:] in files for line in patch.read_text().splitlines() if line.startswith('+++ b/'))
    variants.append((patch.parent.name,patch))
assert len(variants)==13
variants.extend([('discussion_control',data/'maintainer.diff'), ('followup',data/'maintainer.diff')])
report={}
traces={}
initial_lookups={}
def apply(delta):
    subprocess.run(['git','apply','--whitespace=nowarn','-'],cwd=work,input=delta.encode(),check=True)
with TemporaryDirectory() as tmp:
    work=Path(tmp)/'tree'
    def scrub(output):
        return output.replace(str(work.resolve()),'<django>').replace(str(work),'<django>')
    shutil.copytree(src,work,ignore=shutil.ignore_patterns('__pycache__','.git'))
    env={**os.environ,'PYTHONPATH':str(work)+os.pathsep+os.environ.get('PYTHONPATH',''),'PYTHONDONTWRITEBYTECODE':'1'}
    # The official test hunk and the one in the public grading script are the same.
    test='diff --git a/tests/expressions/tests.py'
    delta=(data/'grade.diff').read_text()
    assert delta.count('diff --git')==1
    assert [x for x in delta.splitlines() if x.startswith('+')]==[x for x in (test+(data/'maintainer.diff').read_text().split(test,1)[1]).splitlines() if x.startswith('+')]
    apply(delta)
    testfile=work/'tests/expressions/tests.py'
    initial=testfile.read_text()
    # Only transplant the new test, without moving any unrelated code or fixes forward.
    follow=(data/'followup.diff').read_text()
    added='\n'.join(x[1:]for x in follow.split(test,1)[1].splitlines()if x.startswith('+')and not x.startswith('+++'))
    assert 'def test_select_negated_empty_exists(self):' in added
    ours=textwrap.indent((here/'test_consistency.py').read_text(),'    ')
    marker='\n\nclass FieldTransformTests(TestCase):'
    assert initial.count(marker)==1
    extended=initial.replace(marker,'\n'+added+'\n'+ours+marker)
    for label,patch in variants:
        testfile.write_text(initial)
        for name in files:shutil.copyfile(src/name,work/name)
        if patch:
            apply(patch.read_text().split(test)[0])
        if label=='discussion_control':
            expr=work/files[0]
            before=expr.read_text()
            needle="if self.negated:\n                return '', ()"
            assert before.count(needle)==1
            expr.write_text(before.replace(needle,"if self.negated:\n                return '%s = %s', (1, 1)"))
        elif label=='followup':
            apply(follow.split(test,1)[0])
        cmd=[sys.executable,'-B','tests/runtests.py','--verbosity','1','--settings=test_sqlite','--parallel','1','expressions.tests']
        res=subprocess.run(cmd,cwd=work,env=env,capture_output=True,text=True,timeout=100)
        text=res.stderr+'\n'+res.stdout
        (dest/(label+'.log')).write_text(scrub(text))
        count=re.search(r'Ran (\d+) tests?',text)
        if not count:print(text[-800:]);raise RuntimeError(label)
        testfile.write_text(extended)
        cmd[4]='2'
        late=subprocess.run(cmd,cwd=work,env=env,capture_output=True,text=True,timeout=100)
        latertext=late.stderr+'\n'+late.stdout
        assert 'Ran 167 tests' in latertext,latertext[-600:]
        small=[]
        for method in ['test_negated_empty_exists','test_select_negated_empty_exists','test_negated_empty_exists_inside_case']:
            line=next(x for x in latertext.splitlines() if x.startswith(method+' ('))
            small.append(line.rsplit(' ',1)[-1])
        details=[x for x in latertext.splitlines()if any(k in x for k in ['test_negated_empty_exists','test_select_negated_empty_exists','sqlite3.OperationalError:', 'django.db.utils.OperationalError:', 'AssertionError:', 'Ran 167 tests','OK (skipped=', 'FAILED ('])]
        (dest/(label+'-extra.log')).write_text(scrub('\n'.join(details)+'\n'))
        outcome=subprocess.run([sys.executable,'-B',str(here/'columns.py')],cwd=work,env=env,capture_output=True,text=True,check=True)
        probe=json.loads(outcome.stdout)
        traces[label]=probe.pop('trace')
        initial_lookups[label]=probe.pop('initial_lookup')
        report[label]=dict(suite_pass=res.returncode==0,suite_count=int(count[1]),original=small[0],upstream=small[1],ours=small[2],extended_pass=late.returncode==0,**probe)
        print(label,count[1],res.returncode,small,''.join('+' if a['ok'] else 'E' if a['error'] else '-' for a in probe['observations']),flush=True)
(dest/'orm.json').write_text(json.dumps(report,indent=2,ensure_ascii=False))
(dest/'trace.json').write_text(json.dumps(traces,indent=2,ensure_ascii=False))
(dest/'lookup.json').write_text(json.dumps(initial_lookups,indent=2,ensure_ascii=False))
with (dest/'orm.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['revision','suite_pass','suite_count','inner_query','placement','expected','result','error','pass','sql_before_driver','parameters'])
    for label,r in report.items():
        for a in r['observations']:
            sql,params=a['queries'][0]if a['queries']else ('',[])
            w.writerow([label,int(r['suite_pass']),r['suite_count'],a['mode'],a['form'],json.dumps(a['expected']),json.dumps(a['result']),a['error'],int(a['ok']),sql,json.dumps(params)])

with (dest/'suite.csv').open('w',newline='')as f:
    w=csv.writer(f)
    w.writerow(['revision','original_module_ok','original_where','next_django_test','our_case_test','extended_module_ok'])
    for label,r in report.items():
        w.writerow([label,int(r['suite_pass']),r['original'],r['upstream'],r['ours'],int(r['extended_pass'])])
