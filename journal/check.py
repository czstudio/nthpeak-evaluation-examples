"""Recalculate the journal examples and audit the forty-three study tables offline."""
from pathlib import Path
import csv, json, shutil, subprocess, sys, tempfile, math
source=Path(__file__).resolve().parents[1]
def run(path):
    return subprocess.check_output([sys.executable,'-B',path.name],cwd=path.parent,text=True).strip()
def compare(a,b,label):
    if a==b:return
    raise ValueError(f'{label} differs from the published result')
def compare_csv(path,reference):
    def read(p):
        with p.open(newline='',encoding='utf-8') as f:return list(csv.reader(f))
    a,b=read(path),read(reference)
    compare(len(a),len(b),path.name)
    for i,(r,t) in enumerate(zip(a,b)):
        compare(len(r),len(t),path.name)
        for x,y in zip(r,t):
            if x==y:continue
            if not math.isclose(float(x),float(y),abs_tol=1e-12,rel_tol=1e-12):
                raise ValueError(f'{path.name} row {i+1}: {x} differs from {y}')
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    journal=root/'journal'
    shutil.copytree(source/'journal',journal)
    expected=json.loads((journal/'results.json').read_text(encoding='utf-8'))
    compare(len(expected),43,'example count')
    for i in range(1,44):
        fn=journal/f'{i:02}.py'
        compare(run(fn),expected[str(i)].strip(),fn.name)
    print('43 journal calculations match')
    for folder,commands,tables in [
        ('sessions',['sessions.py','verify.py'],['budget.csv', 'sessions.csv']),
        ('timegain',['gains.py','verify.py'],['gain_bounds.csv', 'witness.csv']),
        ('triples',['enumerate_cases.py','verify.py'],['batch.csv', 'triples.csv']),
        ('rights',['manifest.py','verify.py'],['coverage.csv', 'packages.csv']),
        ('fit',['fit.py','verify.py'],['clearance.csv']),
        ('chemistry',['grade.py','verify.py'],['answers.csv', 'grading.csv']),
        ('sector',['probes.py','verify.py'],['probes.csv', 'rules.csv']),
        ('decay',['interval.py','verify.py'],['intervals.csv']),
        ('crossover',['replay.py','verify.py'],['replays.csv','alignments.csv','bounds.csv']),
        ('paired',['test_exact.py','exact.py'],[]),
        ('django',['analyze.py'],[]),
        ('retirement',['retire.py','audit.py'],['histogram.csv','summary.csv','panels.csv','audit.csv']),
        ('fork',['pairs.py'],['pairs.csv','trio.csv','compatible.csv']),
        ('looks',['stopping.py','compare.py'],['operating.csv','calibration.csv','first.csv','matched.csv']),
        ('retry',['replay.py','sensitivity.py','bootstrap.py'],['gate.csv','pairs.csv','strata.csv','summary.csv','switch.csv','profiles.csv','bounds.csv','contrasts.csv','bootstrap.csv']),
        ('claims',['replay.py', 'check.py', 'fresh.py', 'schedule.py', 'robust.py', 'mix.py', 'minimax.py', 'weights.py'],['frontier.csv', 'mixture.csv', 'readout.csv', 'regret.csv', 'restart.csv', 'schedules.csv', 'stress.csv', 'traces.csv', 'weighting.csv']),
        ('migration',['replay.py', 'sweep.py', 'verify.py', 'sampling.py', 'batches.py', 'twice.py', 'independent.py'],['batches.csv', 'loaders.csv', 'minimum.csv', 'panels.csv', 'sampling.csv', 'supports.csv', 'twice.csv']),
        ('ledger',['audit.py','controls.py','density.py','fixtures.py','influence.py'],['bounds.csv','paired.csv','groups.csv','sensitivity.csv','overlap.csv','fixtures.csv','placement.csv','influence.csv','report.csv']),
        ('vendor',['grid.py', 'controls.py', 'logic.py', 'proof.py'],['grid.csv', 'panel.csv', 'extra.csv', 'survivors.csv', 'random.csv']),
        ('tolerance',['sweep.py', 'boundary.py', 'independent.py', 'spacing.py', 'fine.py'],['sweep.csv', 'corners.csv', 'boundary.csv', 'spacing.csv', 'fine.csv']),
        ('robot',['windows.py', 'overlap.py', 'leakage.py', 'prefix.py', 'verify.py'],['neighbors.csv', 'summary.csv', 'groups.csv', 'cross.csv', 'exposure.csv', 'prefix.csv']),
        ('cad',['audit.py', 'contrast.py', 'checks.py', 'robustness.py', 'generators.py', 'testextra.py'],['predictions.csv', 'pairs.csv', 'sensitivity.csv', 'series.csv', 'robustness.csv', 'blocked.csv']),
        ('startup',['bounds.py', 'paired_logs.py', 'certify.py'],['bounds.csv', 'nights.csv', 'certificates.csv']),
        ('expert',['replay.py', 'check.py', 'distance.py', 'families.py', 'exercise.py', 'challenge.py', 'collisions.py'],['cases.csv', 'wide-cases.csv', 'power.csv', 'wide-power.csv', 'panels.csv', 'signatures.csv', 'families.csv', 'exercise.csv', 'key.csv', 'challenge.csv']),
        ('units',['units.py', 'audit.py', 'panel.py', 'repair.py'],['boundaries.csv', 'summary.csv', 'routes.csv', 'pairs.csv', 'own.csv', 'panel.csv', 'replay.csv', 'agreement.csv']),
        ('handoff',['audit.py','verify.py','draws.py','recovery.py','sensitivity.py'],['tables.csv','draws.csv','recovery.csv']),
        ('pick',['recover.py','select_file.py','audit.py','dependence.py','overlap.py'],['margins.csv','limits.csv','histograms.csv','selectors.csv','gaps.csv','witness.csv','vertices.csv','dependence.csv','overlap.csv']),
        ('map',['screen.py','batch.py','tail.py','share.py','flip.py'],['screen.csv','means.csv','effort.csv','groups.csv','batch.csv','bounds.csv','extra.csv','share.csv','flip.csv']),
        ('stop',['replay.py','audit.py','check.py','compare.py','shuffle.py'],['orders.csv','summary.csv','audit.csv','hazards.csv','exposure.csv','compare.csv','deletion.csv','shuffle.csv']),
        ('context',['score.py','audit.py','contrast.py','sensitivity.py'],['curves.csv','histogram.csv','ties.csv','uniform.csv','paired.csv','contrast.csv','sensitivity.csv']),
        ('rework',['bounds.py','decision.py','sequential.py','alternatives.py','audit.py'],['alternatives.csv','laws.csv','pilots.csv','bounds.csv','decision.csv','stress.csv','early.csv']),
        ('tone',['run.py','score.py','fit.py','offset.py','continuous.py'],['continuous.csv','peaks.csv','scores.csv','changes.csv','fit.csv','trace.csv','offset.csv']),
        ('cite',['score.py','audit.py','mix.py','matched.py','random_check.py','sensitivity.py'],['budgets.csv','depth.csv','structure.csv','mix.csv','matched.csv','resample.csv']),
        ('variance',['run.py','verify.py','controls.py'],['controls.csv','origins.csv','cases.csv','summary.csv','twins.csv']),
        ('search',['analyze.py','checks.py','race.py'],['curve.csv','budget.csv','winners.csv','masks.csv','lottery.csv','rankcheck.csv','grid.csv','stages.csv','race.csv']),
        ('mix',['analyze.py','transfer.py','bands.py','near.py'],['ranks.csv','pairs.csv','focus.csv','path.csv','transfer.csv','two.csv','bands.csv','near.csv']),
        ('precision',['analyze.py','audit.py','render.py'],['summary.csv','transition.csv','reversals.csv','audit.csv','questions.csv','key.csv']),
        ('blind',['check.py','tie_check.py'],['panels.csv','ties.csv']),
        ('verdict',['audit.py','check.py'],['scores.csv','tasks.csv','influence.csv','migration.csv','guards.csv']),
        ('acceptance',['sampling.py','contract.py','verify.py'],['plans.csv','frontier.csv','thresholds.csv','contract.csv'])]:
        study=root/folder
        original=source/'studies'/folder
        shutil.copytree(original,study,ignore=shutil.ignore_patterns('raw','base','rerun','__pycache__','.venv'))
        if folder in ('sessions','timegain','triples','rights','fit','chemistry','sector','decay','crossover','fork','looks','retry','verdict','blind','precision','mix','search','variance','cite','tone','rework','context','stop','map','pick','handoff','units','expert','startup','cad','robot','vendor','tolerance','ledger','claims','migration'):
            for name in tables:(study/name).unlink()
        for command in commands: result=run(study/command)
        if folder=='precision':
            for x in ['21019-plain.svg','21019-annotated.svg']:compare((study/x).read_bytes(),(original/x).read_bytes(),x)
        if folder=='paired':compare(result,(study/'exact-results.csv').read_text().strip(),folder)
        if folder=='django':compare(result,(study/'results.txt').read_text().strip(),folder)
        for table in tables:
            if folder in ('sessions','timegain','triples','rights','fit','chemistry','sector','decay','variance','cite','rework','context','stop','map','pick','handoff','units','expert','startup','cad','robot','vendor','tolerance','ledger','claims','migration'):compare((study/table).read_text(),(original/table).read_text(),table)
            else:compare_csv(study/table,original/table)
        print(folder,'matches the archived results')

    for folder,commands,tables in [
        ('credit', [('analyze.py','results.txt'),('check.py','checks.txt')], []),
        ('sheet', [('analyze.py','results.txt'),('check.py','checks.txt')], []),
        ('preview', [('analyze.py','summary.txt'),('check.py','checks.txt'),('controls.py','controls.txt')], ['results.csv','controls.csv'])]:
        study=root/folder
        original=source/'studies'/folder
        shutil.copytree(original,study,ignore=shutil.ignore_patterns('__pycache__'))
        for script,reference in commands:
            compare(run(study/script),(original/reference).read_text().strip(),folder+'/'+script)
        for table in tables:compare_csv(study/table,original/table)
        print(folder,'matches the archived results')
