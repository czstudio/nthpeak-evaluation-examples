# Sources and design decisions

The 26 links below supply context and method choices. They are not 26 independent experiments. Numerical results use the [eleven pinned summaries](../retirement/sources.csv) only.

- [github.com · apex-swe](https://github.com/Mercor-Intelligence/apex-swe) — Mercor APEX-SWE describes debugging with logs and dashboards. Ask what information is initially available. This does not document a vendor sampling policy.
- [surgehq.ai · dayjob-accounting](https://surgehq.ai/benchmarks/dayjob-accounting) — Surge AI reports 50 accounting assignments spanning 1,302 files. A file draw would give more mass to large assignments.
- [www.nthpeak.tech · data-catalog](https://www.nthpeak.tech/data-catalog) — Nth Peak lists 2,000 SWE-Pro tasks and 69 repositories, with an 80-task evaluation. These totals cannot reveal the pilot mix.
- [openai.com · introducing-swe-bench-verified](https://openai.com/index/introducing-swe-bench-verified/) — The original Verified announcement describes 500 examples and human review. We use this fixed roster.
- [openai.com · why-we-no-longer-evaluate-swe-bench-verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) — The later critique discusses grading and contamination. Resolved is an archived status, not a warranty of patch correctness.
- [www.swebench.com · evaluation](https://www.swebench.com/SWE-bench/guides/evaluation/) — The evaluation guide specifies containerized execution. This analysis reads outcomes without rebuilding containers.
- [www.swebench.com · datasets](https://www.swebench.com/SWE-bench/guides/datasets/) — The dataset guide separates the 500 Verified instances from other splits. Do not pool them.
- [github.com · experiments](https://github.com/SWE-bench/experiments) — The upstream archive is the source of the run summaries. See the pinned per-run links in ../retirement/sources.csv.
- [arxiv.org · 2310.06770](https://arxiv.org/abs/2310.06770) — The original task links a repository and an issue to a proposed repair. The issue is our selection unit.
- [arxiv.org · 2607.07946](https://arxiv.org/abs/2607.07946) — DeepSWE has a different repository mix. Its figure illustrates the danger of transferring coverage estimates.
- [arxiv.org · 2610.24206](https://arxiv.org/abs/2610.24206) — SWE-Bench Pro V2 discusses revising tasks. Freeze the sampling frame before drawing IDs.
- [online.stat.psu.edu · Lesson01](https://online.stat.psu.edu/stat506/Lesson01) — The uniform baseline means all subsets of the given size are equally likely within each repository.
- [online.stat.psu.edu · Lesson06](https://online.stat.psu.edu/stat506/Lesson06) — Strata are nonoverlapping groups. Repository-weighted and equally weighted summaries answer different questions.
- [online.stat.psu.edu · Lesson07](https://online.stat.psu.edu/stat506/Lesson07) — Cluster sampling is distinct from stratifying by project. Multiple rows from a single incident need a declared unit.
- [online.stat.psu.edu · Lesson03](https://online.stat.psu.edu/stat506/Lesson03) — Known inclusion probabilities are needed for inverse-probability correction. An unseen candidate pool cannot simply be reweighted by project size.
- [online.stat.psu.edu · Lesson08](https://online.stat.psu.edu/stat506/Lesson08) — A systematic sampling scheme is another design and can depend on order. Our design does not take the first row of a sorted export.
- [scikit-learn.org · cross_validation.html](https://scikit-learn.org/stable/modules/cross_validation.html) — Model selection and held-out assessment have separate roles. Here the source of selection is the item list itself.
- [scikit-learn.org · common_pitfalls.html](https://scikit-learn.org/stable/common_pitfalls.html) — The leakage discussion motivates isolating assessment from development. Our result does not establish training leakage.
- [scikit-learn.org · sklearn.model_selection.GroupKFold.html](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html) — Group-disjoint splitting keeps a group in a single test fold. Our one-per-project sample does not test transfer to unseen projects.
- [developers.google.com · dividing-datasets](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets) — A separate test set is a useful starting point. Its construction still has to reflect the target population.
- [docs.scipy.org · scipy.stats.hypergeom.html](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.hypergeom.html) — The hypergeometric law governs how many screening successes appear in each candidate set without replacement.
- [docs.scipy.org · scipy.stats.poisson_binom.html](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.poisson_binom.html) — Independent Bernoulli trials with different probabilities motivate the convolution. Unequal issue weights require a weighted sum rather than the ordinary Poisson-binomial count.
- [docs.python.org · fractions.html](https://docs.python.org/3/library/fractions.html) — Exact fractions avoid rounding gate probabilities during convolution.
- [docs.python.org · math.html#math.comb](https://docs.python.org/3/library/math.html#math.comb) — Integer binomial coefficients count unordered subsets with distinct elements.
- [www.swebench.com · www.swebench.com](https://www.swebench.com/) — The leaderboard distinguishes the Bash Only setting. Our conclusions use the pinned runs rather than a live rank.
- [github.com · mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) — mini-SWE-agent describes the bash interface. A common interface does not imply statistical independence.
