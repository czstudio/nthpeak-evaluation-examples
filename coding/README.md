# Coding-Agent Regression Tests That Catch Bugs Unit Tests Miss

[中文](README.zh.md) · [Nth Peak](https://www.nthpeak.tech/) · [GitHub v1.22.1](https://github.com/czstudio/nthpeak-evaluation-examples/tree/d4d716ad74c3d6fef2744535c0678a207a9c2a9a/coding)

A ledger patch can pass every named unit test yet return `18` signed ledger units instead of `8`. In this public calibration example accompanying [Coding-Agent Regression Tests](https://www.nthpeak.tech/blog/coding-agent-regression-tests), three posted events—`X = ("A", 1, 10, True)`, `Y = ("B", 1, 7, True)`, and `Z = ("A", 2, -2, True)`—show how regressions evade small test suites.

The starter `ledger.totals` deduplicates posted rows by `event` alone, ignoring `account`. On `XZX`, which touches only account `A`, ignoring `account` has no effect, so the starter returns `{"A": 8}` (matching the oracle). An adjacent-only patch passes all named tests but returns `{"A": 18}` because the intervening `Z` makes the patch forget the first `X`. The second `X` adds another 10.

A single pass/fail label for the full output hides what changed on `XYX`. The starter drops `Y` (`{"A": 10}`), while the adjacent-only patch double-counts `X` (`{"A": 20, "B": 7}`). Under account-level grading, however, `XYX` does show a regression on account `A` (`10` vs `20`).

Four of the six length-three `PQP` failures (`XZX`, `ZXZ`, `YZY`, `ZYZ`) pass on the starter and isolate whole-output regressions. Here P and Q denote different event symbols.

## Run the comparison

Use Git and Python 3.10 or later. Review the [three patches](patches/) before running them. Temporary directories provide no sandbox. Use a full clone so Git can read the pinned baseline.

```sh
git clone https://github.com/czstudio/nthpeak-evaluation-examples.git
cd nthpeak-evaluation-examples
python3 -B coding/compare_patches.py
```

The [runner](compare_patches.py) checks four input files against the pinned commit, applies each patch separately, and compares the results with [expected.json](expected.json). A successful run reproduces the expected passes and failures.

`d4d716ad74c3d6fef2744535c0678a207a9c2a9a`

## Paired outcomes on the same inputs

|Version|Named tests passed|Fixed|Regressed|Both pass|Both fail|
|---|---:|---:|---:|---:|---:|
|starter|3/4|0|0|1,012|8,828|
|shortcut|3/4|8|977|35|8,820|
|adjacent|4/4|392|876|136|8,436|
|reference|4/4|8,828|0|1,012|0|

The last four columns compare each version with the starter on all 9,840 nonempty traces of lengths one through eight. Adjacent deduplication fixes 392 traces and breaks 876 of the 1,012 that originally passed. Each trace counts once. Production frequencies are unknown.

## Limitations

- The patches are public examples written for this exercise. No models or vendors were evaluated.
- The trace sweep checks posted rows (`posted=True`) only, omits multi-trial variance and cost, and uses exhaustive enumeration that does not scale to production repositories.

## Question for Evaluation Vendors

Can you provide a runnable sample with a defective patch that passes your named tests, showing how your harness distinguishes regressions from pre-existing starter failures?
