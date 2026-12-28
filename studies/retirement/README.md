# When should an evaluation team retire a task?

[Nth Peak article](https://www.nthpeak.tech/blog/rl-environment-cost#pilot-screening) · [中文研究](https://www.nthpeak.tech/zh/blog/rl-environment-cost#pilot-screening) · [SWE-bench snapshot](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified)

On 500 SWE-bench Verified issues, the three highest-scoring submissions in this eleven-run panel had 80 shared misses. The other eight recorded 33 successes on 21 of those issues, including five successes on django__django-11265. Dropping all 80 would remove 39,412 recorded calls from the ledger. This retrospective exercise neither estimates training value nor identifies defective tasks. The top three were selected using the full archive. One submission per system gives no estimate of rerun variance.

## Reproduce offline

Run from this directory using Python 3.10+ with its standard library. Copy the directory first if you want to preserve your CSVs. Both programs rewrite their result files.

```sh
python3 retire.py
python3 audit.py
```

- [patterns.csv](patterns.csv) has one row per distinct outcome pattern. Keep the first column as **text**, including leading zeros. In header order each 1 is a resolved issue for that run. The remaining columns give issue counts and sums of API calls for each run. No prompts, model patches, private tasks or raw logs are included.
- [histogram.csv](histogram.csv) groups issues by the number of resolving submissions.
- [panels.csv](panels.csv) contains all 2,046 nonempty proper pilot subsets. Retire an issue if every pilot member missed it. Hidden issues are retired issues with at least one resolution elsewhere. Hidden successes count all such resolutions. Hidden singletons have exactly one recorded solver. Avoided calls exclude the pilot. No fixed conversion to money is assumed.
- [summary.csv](summary.csv) contains **sums** across panels of each size. Divide by the number of panels for means. For three submissions the pooled hidden share is 5,568 / 15,303. The unweighted mean of within-panel shares is different.
- [audit.csv](audit.csv) fixes the Opus 4.5 high, Gemini 3 Flash high and MiniMax M2.5 high pilot. Select distinct retired issues uniformly without replacement. Independently for each selected issue, choose a uniform subset of the other eight submissions without replacement. All four designs inspect 40 records. For each issue with j successes the conditional miss probability at depth d is C(8−j,d)/C(8,d). The coefficient calculation in audit.py handles issue sampling without replacement exactly.

The two values in [moments.json](moments.json) are the sample variance B of the 80 issue means and the average W of the within-issue sample variances (divisors 79 and 7). For n issues and d runs per issue, the variance of total calls is d²n(1−n/80)B + nd(1−d/8)W by conditioning on the issue sample. This captures variation across audit draws on fixed records, not run-to-run variance or dollar cost. Recompute the two moments with the raw input command below.

## Rebuild from the pinned public inputs

```sh
python3 fetch.py
python3 retire.py raw
python3 audit.py raw
python3 check.py raw
```

The download uses curl and can fall back to GitHub CLI. Start with a fresh raw directory. [runs.txt](runs.txt) and [revision.txt](revision.txt) fix the cohort. [sources.csv](sources.csv) identifies all eleven summaries and records the individual verdict and call count for the five-winner example. The independent check reconstructs each panel directly from issue IDs, then simulates 20,000 audits per design with seed 20261228. Simulation is a numerical check, not the source of the estimates.

**Limitations.** The hardware, harness, API metering and grader matter. The randomization is over a chosen roster of archived submissions. These are neither independent attempts from one model nor a random sample of future systems. A resolved flag does not establish that a repair is correct outside the test suite.

Suggested citation: Nth Peak (2026), *When should an evaluation team retire a task?*, studies/retirement, with the Git commit, upstream revision and pilot composition. Nth Peak supplies evaluation data and RL environments.
