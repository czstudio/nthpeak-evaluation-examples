# How repository weighting changes SWE-bench Verified rankings

Two submissions each solved 379 of 500 issues. Give each of the twelve repositories one vote and MiniMax M2.5 high leads Gemini 3 Flash high by 5.12 percentage points. Omit the two Seaborn issues and Gemini leads by 3.51 points. Of all twelve single-repository omissions, only Seaborn changes the sign of this repository-weighted comparison.

Across 55 pairs, six strict rankings reverse when moving from issue weighting to repository weighting. A tie becoming a win is excluded. The highest issue-weighted submission, Claude Opus 4.5 high, remains first under all twelve single-repository omissions.

## Run offline

From this directory with Python 3.10 or later, run `python3 weights.py`. This checks the headline results with exact fractions from [solved counts](by-repo.csv) and rewrites [55 comparisons](pairs.csv) and [12 exclusions](omissions.csv). Pair gaps are first minus second. Omission gaps are MiniMax minus Gemini. All gaps are percentage points. Directions use unrounded values.

To test your mix of work, copy [example.csv](example.csv) to my.csv. Replace the ones with your expected ticket counts per repository. Keep all twelve rows, using zero for excluded projects. Run `python3 weights.py my.csv`. Keep your ticket counts local. This assumes the archived issues represent future work within each project.

## Rebuild from public summaries

Run `python3 fetch.py` in a fresh directory containing these scripts and manifests, followed by `python3 replay.py` and `python3 weights.py`. The download uses curl with an optional GitHub CLI fallback. No model calls. The [upstream snapshot](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified) is fixed by revision.txt. [runs.txt](runs.txt) lists the eleven submissions with the 20260217_mini-v2.0.0_ prefix. Each per_instance_details.json contains the same 500 issue identifiers. No upstream issue texts, patches or raw logs are redistributed.

[scores.csv](scores.csv) reports percentage resolved by issue, by repository, and by repository with at least 20 issues. [sensitivity.csv](sensitivity.csv) recomputes both methods on each subset. [workload.csv](workload.csv) groups issues by number of successful submissions, summing all attempts, including failures. recorded_cost sums upstream cost fields without repricing. Calls are neither tokens nor elapsed time.

This describes a historical sample with one recorded outcome per submission and issue. The exclusions were explored after seeing the results. Different infrastructure, grading errors, contamination and run variance can all affect rankings. Read the [Verified audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) before drawing procurement conclusions.

Cite Nth Peak, *How repository weighting changes SWE-bench Verified rankings*, study version v1.3.0, with the upstream snapshot and weighting rule. [Compare two submissions in your browser](https://www.nthpeak.tech/blog/swe-bench-verified-repository-weighting#seaborn-weight) · [Workload analysis](https://www.nthpeak.tech/blog/rl-environment-cost).
