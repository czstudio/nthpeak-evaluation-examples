"""Follow the very same Django expression from WHERE to SELECT and CASE.
Run in a fresh Python process per checkout with the checkout on PYTHONPATH.
Uses an in-memory database only. Prints the SQL sent to SQLite, including failures.
"""
import json, linecache, sqlite3, sys, django
from django.core.exceptions import EmptyResultSet
from django.conf import settings
settings.configure(INSTALLED_APPS=[],DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':':memory:'}},
                   DEFAULT_AUTO_FIELD='django.db.models.AutoField', USE_TZ=False)
django.setup()
from django.db import models, connection
from django.db.models import Exists, OuterRef, Value, When, Case, Q

class Manager(models.Model):
    name = models.CharField(max_length=50)
    class Meta:
        app_label='desk'
        db_table='manager'
class Employee(models.Model):
    manager = models.ForeignKey(Manager, on_delete=models.CASCADE)
    class Meta:
        app_label='desk'
        db_table='employee'

with connection.schema_editor() as editor:
    editor.create_model(Manager)
    editor.create_model(Employee)
a = Manager.objects.create(pk=1, name='Ada')
qs=Manager.objects.order_by('pk')

def probe(condition, form):
    if form=='where':
        return qs.filter(condition & Q(pk=a.pk)).values_list('pk',flat=True)
    if form=='column':
        return qs.annotate(free=condition).values_list('pk','free')
    if form in ('case','together'):
        label = Case(When(condition, then=Value('free')),default=Value('busy'),
                     output_field=models.CharField())
        if form=='together':
            return qs.annotate(free=condition,status=label).values_list('pk','free','status')
        return qs.annotate(status=label).values_list('pk','status')
    raise ValueError(form)

def run(q, record=False):
    log=[]
    events=[]
    def trace(frame, event, arg):
        name = frame.f_code.co_qualname
        if not frame.f_globals.get('__name__','').startswith('django.db.models.'):
            return
        if event=='exception' and isinstance(arg[1],EmptyResultSet):
            action='EmptyResultSet'
        elif event=='line' and name in ('SQLCompiler.get_select','Case.as_sql','Exists.as_sql'):
            action='line'
        else:
            return trace
        events.append(dict(method=name, action=action, location=frame.f_globals['__name__'],
                           line=frame.f_lineno, source=linecache.getline(frame.f_code.co_filename,frame.f_lineno).strip()))
        return trace
    def collect(execute,sql,params,many,context):
        log.append([sql,params])
        return execute(sql,params,many,context)
    with connection.execute_wrapper(collect):
        if record:
            sys.settrace(trace)
        try:
            ans=list(q)
            err=None
        except Exception as e:
            err=type(e).__name__+': '+str(e)
            ans=None
        finally:
            if record:
                sys.settrace(None)
    if record:
        traces[mode]=events
    return {'result':ans,'error':err,'queries':log}

# Record the original lookup before adding either the second manager or employee 7.
original = run(Manager.objects.filter(~Exists(Manager.objects.none()) & Q(pk=a.pk)))
if original['result'] is not None:
    original['result']=[row.pk for row in original['result']]
b = Manager.objects.create(pk=2, name='Bo')
Employee.objects.create(pk=7, manager=a)
out=[]
traces={}
for mode in ('none','empty_ids','absent','present'):
    rows=Employee.objects.filter(manager_id=OuterRef('pk'))
    if mode=='none':rows=rows.none()
    else:rows=rows.filter(pk__in={'empty_ids':[],'absent':[999],'present':[7]}[mode])
    cond=~Exists(rows)
    truth=[mode!='present',True]
    expected={'where':[1] if truth[0] else [],'column':list(enumerate(truth,1)),
              'case':[(pk,'free' if free else 'busy') for pk,free in enumerate(truth,1)]}
    expected['together']=[(pk,free,'free' if free else 'busy') for pk,free in enumerate(truth,1)]
    for form in ('where','column','case','together'):
        result=run(probe(cond,form),record=form=='together' and mode in ('none','empty_ids','absent'))
        out.append(dict(mode=mode,form=form,expected=expected[form],ok=result['result']==expected[form],**result))
print(json.dumps({'python':sys.version.split()[0],'django':django.get_version(),'sqlite':sqlite3.sqlite_version,'observations':out,'trace':traces,'initial_lookup':original},ensure_ascii=False))
