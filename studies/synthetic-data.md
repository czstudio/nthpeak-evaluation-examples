# Nth Peak Synthetic Evaluation Tables

[中文](synthetic-data.zh.md) · [Data dictionary and column names](https://www.nthpeak.tech/citations/studies.json) · [v1.22.1](https://github.com/czstudio/nthpeak-evaluation-examples/releases/tag/v1.22.1)

Companion dataset card for [Nth Peak](https://www.nthpeak.tech/) release `v1.22.1`. The full repository contains nine synthetic verification exercises and 43 bilingual research studies, some analyzing external published data. This card covers **only the 14 CSVs from eight synthetic studies** (`decay`, `sector`, `chemistry`, `fit`, `rights`, `triples`, `timegain`, and `sessions`), totaling **7,215 table rows**.

Use these tables to test grading tolerances, sampling schedules, and how you divide a fixed budget between environment boots and agent runs. All inputs are synthetic. The tables contain no customer records or live model results.

## Can 300 runs miss a faulty environment?

Suppose an RL environment has a 1% chance of starting in a faulty state. Boots are independent. Every run in a faulty session fails, every run in a healthy session passes, and the grader catches every failure. How often would 300 runs expose the fault?

- **One boot, 300 runs.** The chance of detection is 1%. All 300 runs share the same starting state.
- **300 independent boots, one run each.** The chance of detection rises to `1 − 0.99^300 ≈ 95.10%`.

These probabilities come from the model. The last column of `sessions.csv`, `session_upper_95`, asks a different question. If you see zero failures in `b` independent boots, how high could the underlying fault rate plausibly be? The exact one-sided 95% upper confidence bound is `1 − 0.05^(1/b)`. It falls from 95% after one boot to about 0.99% after 300.

Clone the version used in this example.

```bash
git clone --branch v1.22.1 --single-branch --depth 1 https://github.com/czstudio/nthpeak-evaluation-examples.git && cd nthpeak-evaluation-examples
```

Read the two saved `session_detect` values from the repository root.

```bash
python3 -c "import csv; print([(r['boots'],r['session_detect']) for r in csv.DictReader(open('studies/sessions/sessions.csv')) if r['boots'] in ('1','300')])"
# [('1', '0.0100000000'), ('300', '0.9509591059')]
```

To regenerate both CSVs and check the results independently, run the following command from the repository root.

```bash
(cd studies/sessions && python3 sessions.py && python3 verify.py)
```

## Data Files

| Study and methods | CSV | Rows | Code |
|---|---|---:|---|
| [Why Repeated Runs Inside One Session Underestimate Boot Risk in RL Environments](https://www.nthpeak.tech/blog/harbor-format-rl-environments-guide#dataset-sessions) | [budget.csv](https://www.nthpeak.tech/research-data/v1.22.1/sessions/budget.csv) | 5,151 | [sessions](sessions/) |
| [Why Repeated Runs Inside One Session Underestimate Boot Risk in RL Environments](https://www.nthpeak.tech/blog/harbor-format-rl-environments-guide#dataset-sessions) | [sessions.csv](https://www.nthpeak.tech/research-data/v1.22.1/sessions/sessions.csv) | 8 | [sessions](sessions/) |
| [Why Aggregate Pass Rates Hide Task-Level Time Gains in Coding Agents](https://www.nthpeak.tech/blog/long-running-coding-agents#dataset-timegain) | [gain_bounds.csv](https://www.nthpeak.tech/research-data/v1.22.1/timegain/gain_bounds.csv) | 33 | [timegain](timegain/) |
| [Why Aggregate Pass Rates Hide Task-Level Time Gains in Coding Agents](https://www.nthpeak.tech/blog/long-running-coding-agents#dataset-timegain) | [witness.csv](https://www.nthpeak.tech/research-data/v1.22.1/timegain/witness.csv) | 800 | [timegain](timegain/) |
| [How Pairwise-Balanced Synthetic Data Can Miss Non-Adjacent Retry Bugs](https://www.nthpeak.tech/blog/synthetic-data-expert-review#dataset-triples) | [batch.csv](https://www.nthpeak.tech/research-data/v1.22.1/triples/batch.csv) | 27 | [triples](triples/) |
| [How Pairwise-Balanced Synthetic Data Can Miss Non-Adjacent Retry Bugs](https://www.nthpeak.tech/blog/synthetic-data-expert-review#dataset-triples) | [triples.csv](https://www.nthpeak.tech/research-data/v1.22.1/triples/triples.csv) | 108 | [triples](triples/) |
| [When Shallow and Complete Game Asset Inventories Produce Identical Histograms](https://www.nthpeak.tech/blog/game-asset-rights-matrix#dataset-rights) | [coverage.csv](https://www.nthpeak.tech/research-data/v1.22.1/rights/coverage.csv) | 3 | [rights](rights/) |
| [When Shallow and Complete Game Asset Inventories Produce Identical Histograms](https://www.nthpeak.tech/blog/game-asset-rights-matrix#dataset-rights) | [packages.csv](https://www.nthpeak.tech/research-data/v1.22.1/rights/packages.csv) | 64 | [rights](rights/) |
| [Why Sorted Pairing Hides Clearance Failures](https://www.nthpeak.tech/blog/chip-cooling#dataset-fit) | [clearance.csv](https://www.nthpeak.tech/research-data/v1.22.1/fit/clearance.csv) | 7 | [fit](fit/) |
| [Why Missing Unit Normalization, Pre-Rounding, and Binary Floats Break Concentration Graders](https://www.nthpeak.tech/blog/grader-calibration#dataset-chemistry) | [answers.csv](https://www.nthpeak.tech/research-data/v1.22.1/chemistry/answers.csv) | 964 | [chemistry](chemistry/) |
| [Why Missing Unit Normalization, Pre-Rounding, and Binary Floats Break Concentration Graders](https://www.nthpeak.tech/blog/grader-calibration#dataset-chemistry) | [grading.csv](https://www.nthpeak.tech/research-data/v1.22.1/chemistry/grading.csv) | 12 | [chemistry](chemistry/) |
| [Radius or Diameter? Auditing Visual Math Probes with Ordered Signatures](https://www.nthpeak.tech/blog/radius-diameter#dataset-sector) | [probes.csv](https://www.nthpeak.tech/research-data/v1.22.1/sector/probes.csv) | 15 | [sector](sector/) |
| [Radius or Diameter? Auditing Visual Math Probes with Ordered Signatures](https://www.nthpeak.tech/blog/radius-diameter#dataset-sector) | [rules.csv](https://www.nthpeak.tech/research-data/v1.22.1/sector/rules.csv) | 16 | [sector](sector/) |
| [Why Rounded Chart Labels Break Fixed-Tolerance AI Grading](https://www.nthpeak.tech/blog/replaying-experiments#dataset-decay) | [intervals.csv](https://www.nthpeak.tech/research-data/v1.22.1/decay/intervals.csv) | 7 | [decay](decay/) |

## Interpretation Limits

A row can represent a rounding step, a rule pair, a budget choice, or a summary of many cases. Keep the tables separate when designing a training or evaluation split.

Several tables count the same case more than once. In `answers.csv`, four spellings of a unit turn 241 grid points into 964 rows. Each of the 27 traces in `triples.csv` appears in four panels. The 64 switch combinations in `packages.csv` can lead to identical asset sets. Other tables, including `grading.csv` and `coverage.csv`, summarize many cases. The 7,215 rows therefore cannot be treated as independent observations.

The live catalog includes many studies. Select entries with `data.version == "v1.22.1"` and `data.origin == "synthetic"`. Each file has a download URL, a row count, column names and English and Chinese notes. The release archive preserves the CSVs used here.
