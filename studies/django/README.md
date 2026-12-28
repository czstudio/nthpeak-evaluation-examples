# Eleven SWE-bench patches and the test Django added five days later

[Nth Peak article](https://www.nthpeak.tech/blog/coding-agent-regression-tests) · [中文正文](https://www.nthpeak.tech/zh/blog/coding-agent-regression-tests) · [Django ticket](https://code.djangoproject.com/ticket/33482) · [Source URLs](sources.csv)

One deliberately selected task, django__django-15382. All 11 archived submissions in our comparison passed the original local expressions module. Three errored on Django's follow-up test. Two more failed a check that uses the same negated expression as an annotation and in a CASE branch. Six passed the extended module. The tests were chosen after inspecting patches and outputs. Do not interpret this as a failure rate across SWE-bench or a ranking of systems.

## Audit the observations offline

From this directory, Python 3.10+ without third-party packages.

```sh
python3 analyze.py > observed.txt
diff -u results.txt observed.txt
```

[suite.csv](suite.csv) gives module exit status and three named tests. [orm.csv](orm.csv) records 15 versions × four input modes × four placements. The four controls are the original checkout, the initial maintainer fix, an equality suggested in [ticket comment 4](https://code.djangoproject.com/ticket/33482#comment:4) substituted into that fix, and the follow-up implementation layered on the first. The latter is a transplant, not the whole later tree. For the 11 submissions there are 176 rows. Empty SQL means no statement reached the driver. Placeholders are recorded before driver conversion. Identical failures in different cells can come from the same patch.

The script rebuilds expected rows from the fixture, checks the recorded verdicts, then enumerates all subsets of the 16 probes. Exactly 54 of 120 distinct pairs detect all five affected submissions. That is a property of this menu and panel. The uniform distribution is hypothetical. A successful run included one skipped and one expected failure in each module run.

## Repeat the historical experiment

Use a disposable environment without credentials. The command to fetch the public submissions downloads text only. Inspect the 11 patches and the scripts before running the replay. Third-party submissions are linked, not included. The Django diffs are accompanied by [Django's license](django.LICENSE). The grading hunk is preserved as text. The upstream shell script is never executed.

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install asgiref==3.8.1 sqlparse==0.5.3 pytz==2025.2
curl -fsSL https://codeload.github.com/django/django/tar.gz/770d3e6a4ce8e0a91a9e27156036c1985e74d4a3 -o django.tar.gz
mkdir base
tar -xzf django.tar.gz -C base --strip-components=1
.venv/bin/python fetch_inputs.py
```

After reviewing the downloads, run the following with Git installed.

```sh
.venv/bin/python -B replay.py inputs rerun base
diff -u suite.csv rerun/suite.csv
diff -u orm.csv rerun/orm.csv
```

Recorded with CPython 3.11.15 and SQLite 3.50.4. SQL and exception strings may vary with versions. The test module runs twice per version. Additional observations include the pre-driver SQL, bindings, initial lookup and compiler traces. A propagated exception can generate multiple trace events. The later test was already public when these submissions were made. Neither training exposure nor behavior on other database engines is known.

Cite Nth Peak, *Eleven SWE-bench patches and the test Django added five days later* (2026), the exact Git revision, Django baseline and the submission identifiers in sources.csv. Preserve the distinction between the original grading reports and the additional local probes.

## Locating the disagreement

[MiniMax patch](https://swe-bench-submissions.s3.amazonaws.com/bash-only/20260217_mini-v2.0.0_minimax-2-5-high/logs/django__django-15382/patch.diff) · [Recorded compiler events](compiler-trace.csv) · [Selection manifest](../swebench/runs.txt). For the combined .none() query, follow the two compilations from NothingNode.as_sql. The first reaches SQLCompiler.get_select lines 276 and 281. The second reaches Case.as_sql lines 1119 and 1123. Event numbers restart for each input. Repeated exception events on the same call stack describe propagation. The stored trace omits source text. Compare with the minimax-2-5-high entry in rerun/trace.json.
