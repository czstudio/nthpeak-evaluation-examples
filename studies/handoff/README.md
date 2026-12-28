# Does a coding agent’s to-do list beat random review?

[English](https://www.nthpeak.tech/blog/the-unfinished-handoff#review-queue) · [中文](https://www.nthpeak.tech/zh/blog/the-unfinished-handoff#review-queue) · [Reading notes](reading.md)

Source: TokenWave AI, [SWE-CoWork v1](https://arxiv.org/abs/2611.20218v1), Figure 8a (p. 18), §6.3.4 and Appendix F. Claude-Opus-5.5, 101 tasks. Nth Peak publishes research as TokenWave and sells evaluation services. This is a secondary analysis of published aggregates. No new model runs, private logs, individual labels or figure assets are included.

The paper groups 922 failed and 1,477 passing requirements into done, flagged open and unmentioned. The chart reports 28/35/37 and 39/34/27 percent respectively. Exactly 255 of 826 reported done failed. Assume nearest-integer rounding of each share and exhaustive exclusive categories. We use the printed categories as given. A report label is not a claim about the agent's intent. The 153 threads with no follow-up in Fig. 8b use a different unit.

## Reproduce locally

Run these commands in this directory with Python 3.10+ and assertions enabled.

```sh
python3 audit.py
python3 verify.py
python3 draws.py
python3 recovery.py
python3 sensitivity.py
```

- tables.csv contains all 60 compatible tables. "Silent" means unmentioned. "Missed" counts failures outside the open queue. break_even is the ratio of omission risk to open risk, a per-item cost ratio at equal yield. done_vs_random measures the random rate minus the done rate per hundred. best_826 prioritizes omissions then open items under equal costs with no setup. flags_first_826 reverses that order. Select uniformly within a queue.
- draws.csv contains 390 budget and cost pairs. Give each strategy budget n and charge only the omission strategy an incremental c checks. Compare independent samples without replacement of sizes n−c and n. Compute exact hypergeometric probabilities, then store decimal extrema to ten places. Win, tie and loss compare the omission count with the open count. Each column can attain its extreme on a different table. No distribution over tables is implied.
- recovery.csv removes m genuine omissions before any sampling, with no false additions and no extra setup. The low extreme removes failures first, the high extreme removes passes first. The counts of possible tables are not probabilities.
- verify.py checks the counts and supplies a constructed two-stratum reversal. sensitivity.py measures targeted label swaps, not observed label noise.

Optional checks: run `python3 independent.py` with SciPy and NumPy for a second implementation at selected budgets and costs. Run `python3 source_check.py /path/to/paper.pdf` with Poppler installed and inspect Figure 8a visually for the legend order. PDF text extraction varies by version.

All policies assume a frozen requirement register, an exact check of the published verdict and equal value per failure. The sampling distribution is conditional on this finite pool. It does not estimate uncertainty across future repositories or the effect of changing agent instructions.
