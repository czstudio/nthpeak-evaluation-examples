# When the mixed-group count barely moves

[English](https://www.nthpeak.tech/blog/rlvr-verifier-errors#credit) · [中文](https://www.nthpeak.tech/zh/blog/rlvr-verifier-errors#credit) · [Experiment and selection history](../django/README.md)

Run from this directory with Python 3.10+ and the neighboring django directory intact.

    python3 analyze.py | diff -u results.txt -
    python3 check.py | diff -u checks.txt -

The first block of results gives the histogram of distinct rejected submissions across subsets of 1–4 probes. Next come k, d, number of groups, mixed groups, mixed groups containing a reference failure among passes, mixed groups containing only reference failures, and mean within-mixed-group share of positive centered scalar reward on reference failures. d is the number rejected among five failures. Rows for d = 1, 2, 4 are synthetic. Under uniform sampling identities are exchangeable within reference labels. The last block shows individual probe rejection counts.

check.py tests each actual pair against inclusion-exclusion for k = 2 through 11. With C(n,k) zero for k > n, mixed groups number C(11,k) − C(11−d,k) − C(d,k). Mixed groups with a missed failure need at least one rejection and one missed failure, giving C(11,k) − C(11−d,k) − C(6+d,k) + C(6,k). For independent uniform draws replace C(n,k) by n raised to k. checks.txt begins with k, d, mixed probability and conditional probability of at least one miss with replacement. It ends with the hypothetical relabeling (None for baseline), actual grader rejection count, mixed groups of eight, mixed groups with a miss, and mean share. Names in this sensitivity exercise do not indicate additional observed failures.

One purposefully selected Django issue. No model sampling or training. These overlapping groups exhaust a finite menu. They are not independent replications. The reference includes our selected tests. The sign and share refer only to group-centered binary outcomes, before policy or token weighting. Cite the linked article, commit and original Django panel if reusing.
