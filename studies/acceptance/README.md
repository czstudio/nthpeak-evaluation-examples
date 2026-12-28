# How a better demo turned a 96% check into a coin toss

[English study and calculator](https://www.nthpeak.tech/blog/dataset-acceptance-sampling#coverage-cost) · [中文研究与计算器](https://www.nthpeak.tech/zh/blog/dataset-acceptance-sampling#coverage-cost)

This is a **synthetic defect-placement experiment** using a public group-size distribution. No SWE-bench issues, suppliers or model outputs are labelled defective. The only empirical inputs are the 12 repository sizes in [sizes.csv](sizes.csv). Eleven submission summaries in [sources.csv](sources.csv) contain the same issue manifest, not eleven independent samples. The other entries identify relevant NIST/SEMATECH handbook sections, including overlapping editions.

## Reproduce

From this folder with Python 3.10+ and its standard library. The first two commands regenerate the result files.

```sh
python3 -B sampling.py
python3 -B contract.py
python3 -B verify.py
node check-ui.cjs
```

Node.js is only needed to check the browser implementation against all 1,956 exact design/budget pairs. To recheck the source sizes, use [the existing fetcher](../swebench/fetch.py) in a clean folder and run `python3 -B verify_sizes.py ../swebench/raw` here. The default Python calculations read no network data.

## Detection with perfect review

Exactly 25 of 500 fixed records are marked. Draw distinct records with equal probability within each assigned group and independently between groups. Additional pooled draws are uniform without replacement from the remaining IDs. All budgets range from 12 to 500. Group order in sizes.csv breaks ties.

- **flat** draws every record in the sample from the common pool.
- **cover** draws one per group, then samples from the common pool.
- **weighted** starts with one per group, then awards each remaining slot to the non-exhausted group maximizing size divided by (current quota + 1).
- **equal** starts with one per group, then awards each remaining slot to the non-exhausted group with the smallest quota.

[plans.csv](plans.csv) gives the 60-review allocations. [frontier.csv](frontier.csv) lists the highest miss probability over all placements of 25 marks, its complement and one maximizing placement. Ties are possible. For the flat plan the placement is immaterial. [thresholds.csv](thresholds.csv) lists the first budget reaching 95% detection under each rule. These are not lower bounds on every possible design that guarantees coverage.

For a group with size M, quota q and d marks, the miss probability is C(M−d,q)/C(M,q). The ratio for one more mark is (M−d−q)/(M−d) while the current probability is positive. The nonincreasing sequence of ratios in each group makes the greedy choice exact. A separate integer dynamic program maximizes counts of clean samples over all allocations of the same total. Conditional on a clean first stage, every mark remains in the pool.

## Two parties, two error probabilities

[contract.csv](contract.csv) is a separate simple random sampling exercise. Accept a fixed sample if no more than c defects are detected. Require at least 95% acceptance for five defects in the lot and at most 5% acceptance for 25. Under perfect review the smallest such fixed sample is 139, allowing three findings. With independent 80% sensitivity and no false positives it is 175, also allowing three. These illustrative quality targets are not industry standards.

The search uses monotonicity of acceptance in c. It suffices to consider c from zero to five because c=5 always accepts the five-defect lot. The independent check randomly labels detectable defects before sampling instead of after. Fractions are exact until output. These risks exclude correlated reviewer errors, nonresponse, substitution, repeated submissions and any additional veto rule.

Suggested citation: Nth Peak (2026), *How a better demo turned a 96% check into a coin toss*, studies/acceptance, with the exact Git commit, rule, lot counts, sample size and inspection assumptions. Nth Peak supplies training data and evaluation tasks.
