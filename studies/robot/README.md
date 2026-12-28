# 463 robot records, 251 distinct traces

[English](https://www.nthpeak.tech/blog/robot-detours#same-window) · [中文](https://www.nthpeak.tech/zh/blog/robot-detours#same-window) · [Evidence and reading notes](reading.md)

A measurement window is not a verified recovery. These five tasks do not log the action, handoff and follow-up needed to estimate recovery success. Equal integer inputs need not identify the same physical trial.

## Replay

Run in this folder with Python 3.10+ and assertions enabled. The first five commands use only the standard library. They rebuild the main CSV files and check them against supplementary tables. Scores are exact fractions. Existing CSV results are overwritten.

```sh
python3 windows.py
python3 overlap.py
python3 leakage.py
python3 prefix.py
python3 verify.py
```

For a separate parser and distance calculation, and to regenerate the supplementary matched-size, metric and exclusion-radius results, use Python with NumPy.

```sh
python3 independent.py windows.zip
python3 matched.py windows.zip
python3 exhaustive.py
python3 stress.py windows.zip
python3 guard.py windows.zip
python3 verify.py
```

- groups.csv maps one-based records to equivalence classes of the same ordered 15 × 6 integer input. IDs follow first occurrence. cross.csv compares each directed task pair. prefix.csv shortens the inputs before matching.
- exposure.csv gives expectations for a uniform fixed-size record holdout. Scope all pools the files hypothetically. The chance that no group straddles the split is the coefficient of x^m in the product of (1+x^k) over groups of size k, divided by C(n,m).
- neighbors.csv and summary.csv use **point** accuracy within each task. Each point inherits its record label. Ties have uniform weight. pure_copy counts cases where the best sibling is strictly closer than any other record, not evidence of model memorization. The shuffled columns are analytic averages over permutations across records. They are not significance tests.
- matched.csv replaces fourteen points from another record by the query's fourteen siblings, keeping the donor point at the query's time index. The exact average skips donors whose removed points cannot affect the nearest tie. changed counts donor choices whose expected credit differs from the single-point holdout.
- stress.csv checks L1 distance, separate channel sets, exclusion of zero distance, and removal of all records with identical full inputs within each task. guard.csv excludes points in the same record within a radius of the query, including the query. Balanced accuracy gives each observed class equal weight. This diagnostic uses both past and future samples.
- No file is a controller or an operational safety evaluation. The suggested ledger and the 40-event calculation are illustrations.

## Data credit

Luis Seabra Lopes and Luis M. Camarinha-Matos, [Robot Execution Failures](https://doi.org/10.24432/C5M89N), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). windows.zip repackages only the five unchanged lp1.data through lp5.data files from the [source distribution](https://archive.ics.uci.edu/static/public/138/robot+execution+failures.zip). Other archive files are omitted. All group assignments, diagnostic predictions and derived statistics are our calculations.

复算时先按顺序执行前五条命令。所有准确率都按采样点计，整条留出指训练集排除范围。用第二组命令独立核对原始距离和补充实验。原始记录编号从 1 起算，相同的数字序列不等于已确认的同一次物理实验。
