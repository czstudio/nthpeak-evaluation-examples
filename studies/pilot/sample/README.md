# Repository-Stratified Audit Sampling for AI Data Pilots

[中文版](README.zh.md)

Six tasks were inspected. One failed. Why does the estimated defect rate come out to 5%? In this [Nth Peak](https://www.nthpeak.tech/) synthetic example, 20 tasks span `core` (16), `ui` (3), and `docs` (1). Reserving one slot per repository samples `4/16`, `1/3`, and `1/1`. If only `docs01` fails among the inspected tasks, the unweighted rate is `1/6`, whereas manifest-share weighting gives `(16/20)(0/4) + (3/20)(0/1) + (1/20)(1/1) = 1/20`.

The other 14 tasks could all pass or all fail. Either way, the six observations would look exactly the same. The output field `possible_total_defects` gives the logical range of 1 to 15 defects out of 20. The 5% estimate is no guarantee that the lot meets a 5% acceptance threshold.

## Run

From `studies/pilot/sample`:

```bash
python3 -B sample.py manifest.csv 6 17
python3 -B sample.py manifest.csv 6 17 --outcomes outcomes.csv
```

The first command draws six tasks with seed 17. The second repeats the draw and scores the supplied outcomes. Compare its output with [expected.json](expected.json). Run `python3 -B -m unittest -v` to check the fixture and weighting.

Use these exact CSV headers when preparing the files. Use `task_id,repository` (`manifest.csv`) and `task_id,defect` (`outcomes.csv`, values `0` or `1`), with unique IDs, no blanks or surrounding whitespace, and outcomes matching the drawn IDs.

## Method

`sample.py` requires a budget between repository count and total tasks. It reserves one slot per repository, allocates the rest proportionally to `size - 1` using largest remainders (ties go to the alphabetically earlier repository), samples without replacement per repository, and weights stratum rates with exact `Fraction` arithmetic.

## Controls and Limits

Freeze the manifest, budget, and defect rules before choosing a random seed. Never switch seeds after seeing a draw. Record `manifest_sha256`, the first draw, and `python3 -V`, since `random.Random.sample` can vary across Python versions. The script rejects mismatched IDs but cannot catch a changed seed or a substitute filed under an original ID.

Define launch-failure rules upfront. Keep the original task and log failures. Score `1` if classified as a defect, or resolve and rerun. If unresolved, report an incomplete audit.

Unsampled outcomes remain unknown (`0/4` does not prove `core` is defect-free). Six tasks yield no precise confidence interval, and one draw from `ui`'s three tasks cannot estimate within-repository variance. These synthetic fixtures assume accurate binary labels, apply only to the listed manifest (which may carry selection bias), and support no inference about any supplier. See the [AI data provider pilot](https://www.nthpeak.tech/blog/ai-data-provider-pilot).

## What if a different task failed?

Keep the six inspected IDs fixed. Move the defect from `docs01` to `core05`. One task still fails, but a sampled core task represents four of the 20 tasks in the manifest. The weighted estimate rises from 5% to 20%.

| Failed task | Raw fraction | Weighted estimate | Draws including this task |
|---|---:|---:|---:|
| docs01 | 1/6 | 5% | 5,460 of 5,460 |
| ui01 | 1/6 | 15% | 1,820 of 5,460 |
| core05 | 1/6 | 20% | 1,365 of 5,460 |

Now change the experiment. Suppose we know that **only core05 fails in the entire batch**. Draw four core tasks, one ui task and the only docs task uniformly within repositories. There are `C(16,4) × C(3,1) × C(1,1) = 5,460` equally likely samples. Three quarters miss the defect and report zero. The other quarter report 20%. The average is exactly 5%, even though no individual sample reports 5%.

Run `python3 -B sensitivity.py` here and compare the six rows with [sensitivity.csv](sensitivity.csv). The [script](sensitivity.py) scores each possible placement in the original sample and counts inclusion across every possible draw. The final column assumes one defect in the whole batch. The original audit cannot establish that assumption.
