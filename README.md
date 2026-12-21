# Nth Peak evaluation examples

Four small, synthetic exercises for testing a grader before evaluating a model. All answers are public. Exclude these examples from scored holdouts. No customer data or commercial task collections are included.

## Reproduce all four examples

Download the [release archive](https://github.com/czstudio/nthpeak-evaluation-examples/archive/refs/tags/v1.1.0.zip) and open the extracted directory. With [uv](https://docs.astral.sh/uv/) installed, run:

```sh
uv run reproduce.py
```

The command installs openpyxl and Pillow in an isolated environment and writes a JSON report. It checks the two different coding failures, numerical verdicts, workbook formulas and cached totals, pixel differences inside both legend regions, the absence of differences elsewhere, and the ten fictional paired outcomes. A discrepancy stops the run with a nonzero exit code.

For an actual spreadsheet recalculation, install LibreOffice and run:

```sh
uv run reproduce.py --recalculate
```

This changes the quantity to six in temporary copies and checks the recalculated totals of 72 and 60. The original files stay unchanged. Compare the output to [the complete expected report](expected.json). Without LibreOffice, the first command skips the six-unit intervention. For individual coding and science checks, Python alone is enough.

## 1. Does a fix preserve retry handling?

Use Python 3.10 or later, standard library only. From the repository root run each command separately.

```sh
python3 coding/grade.py starter
python3 coding/grade.py shortcut
python3 coding/grade.py reference
```

Repair only `coding/ledger.py`. Each account has its own event IDs. Count only the first posted occurrence per account and event. Amounts are signed integer units. Pending events do not reserve an ID. The first two commands intentionally exit 1 before repair. The reference exits 0. Rerun the starter after your change.

|Version|Shared ID|Retry|Pending then posted|Adjustment|
|---|---|---|---|---|
|Starter|Fail|Pass|Pass|Pass|
|Remove deduplication|Pass|Fail|Pass|Pass|
|Reference|Pass|Pass|Pass|Pass|

A single regression test rewards the shortcut. Even the two scores of 3/4 obscure which requirement broke. Retain case-level outcomes. This is a teaching fixture with visible tests, not a secure execution environment. Run only reviewed code.

## 2. Can a reviewer replay a numerical grade?

Run `python3 science/replay.py`. Population and sample standard deviations of [2, 4, 6] are 1.632993 and 2.000000 ms. Only the first matches the population specification within 0.001 ms. The five separate boundary controls should return pass, fail, pass, fail, pass. See [replay record](https://www.nthpeak.tech/blog/scientific-replay-record) and [near-zero tolerances](https://www.nthpeak.tech/blog/scoring-near-zero).

## 3. Did a workbook edit preserve the formula?

Extract [the workbook kit](agents/workbook-audit.zip). Follow README.txt in a recalculating spreadsheet application. Change the quantity to six in copies of both outputs. The valid total becomes 72 and the invalid one stays at 60. Check Notes!B2 separately. [Method and five checks](https://www.nthpeak.tech/blog/spreadsheet-agent-side-effects).

## 4. Does a legend reveal the answer?

Extract [the chart pair](charts/legend-test.zip). Send each PNG and question.txt separately to a fresh evaluator. Keep reviewer-only.txt and practice.csv out of the input. The paired outcomes are fictional. [Interpret the contrast](https://www.nthpeak.tech/blog/chart-legend-leakage).

## Citation and reuse

Cite Nth Peak, *Evaluation examples*, the exercise name and the specific Git commit you used. Link to the corresponding method and report any changes to inputs or scoring. These files are public for inspection. Contact contact@nthpeak.tech for redistribution or training rights. Commercial collections are scoped separately.
