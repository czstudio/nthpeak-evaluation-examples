# SWE-bench Verified · How can a positive bootstrap interval coexist with a p-value of 0.469?

[中文](README.zh.md) · [Full study](https://www.nthpeak.tech/blog/swe-bench-verified-repository-weighting)

MiniMax M2.5 high and Gemini 3 Flash high each solved 379 of 500 SWE-bench Verified issues. With equal repository weights the gap is +5.115 percentage points for MiniMax. The central 95% paired bootstrap interval runs from +0.75 to +9.21 points. Dropping Seaborn after seeing the results gives −3.51 [−8.28, +0.96]. That is a sensitivity check, not grounds for exclusion.

Hide the system names on the two Seaborn tickets. Each has one winner. Reveal the names and both winners turn out to be MiniMax. If independent fair coins decided the winner of each contested ticket, the chance of two MiniMax wins would be one in four. The chance of a sweep by either system would be one in two. In our bootstrap a MiniMax sweep happens every time. Both slips in the bag say MiniMax.

Of the 500 tickets, 444 have identical verdicts. Swapping their labels changes nothing. The other 56 each admit two orientations. Hold fixed the identities of the contested tickets, their repositories and all project sizes. Independently flip the winner on each contested ticket with probability one half. Under this null the conditional distribution of winners is jointly invariant to swapping the labels on any subset of contested tickets, a substantially stronger claim than equal average scores.

With equal repository weights, a single exclusive win in a project of size n contributes ±100/(12n) percentage points. One Seaborn win is worth 4.167 points. A Django win is worth 0.036. If k of m contested tickets in a project go to MiniMax, its net contribution is (2k−m)×100/(12n). There are C(m,k) ways to allocate those wins. Multiply the counts across projects and merge identical sums. This lets us count the whole distribution without visiting 72 quadrillion assignments.

Of 72,057,594,037,927,936 equally likely assignments, 33,797,938,373,060,038 give an absolute gap at least as large as the one observed. The exact two-sided p-value is 0.4690. Under issue weighting the observed gap is zero, so every assignment qualifies and p is 1. Neither result establishes equivalence. For that we would first need a margin small enough to ignore in practice.

Each calculation asks us to accept a different uncomfortable premise. Resampling old tickets cannot teach us about an unseen Seaborn loss. Independent swaps assume a shared failure mode cannot push a whole group of tickets in the same direction under the null. If one debugging habit decided both plotting issues, one coin might be more credible than two. The score sheet alone cannot settle this. In a follow-up evaluation we would specify failure groups and the unit of exchange before seeing system identities or results.

## Reproduce

From this directory, use Python 3.10+ with the standard library. The first command is offline. The last two fetch the pinned public summaries and rerun 20,000 paired draws within fixed repositories, seed 20261227. No model calls. The interval uses sorted positions 500 and 19,500. It excludes run-to-run variation and new projects.

```sh
python3 exact.py
python3 fetch.py
python3 paired.py raw
```

[Input](paired-counts.csv) · [Exact results, including 12 exploratory omissions](exact-results.csv) · [Bootstrap output](paired-results.txt) · [SWE-bench source](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified)

Nth Peak (2026). *Paired label swaps on SWE-bench Verified*. Cite the Git commit, the upstream revision and the weighting rule.
