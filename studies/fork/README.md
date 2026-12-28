# Two 379s and a missing intersection

[English](https://www.nthpeak.tech/blog/sft-rl-on-policy-distillation#same-score) · [中文](https://www.nthpeak.tech/zh/blog/sft-rl-on-policy-distillation#same-score)

Run `python3 pairs.py` (Python 3.10+, standard library) to overwrite the three result CSVs. Inputs are the adjacent [outcome histogram](../retirement/patterns.csv) and [source manifest](../retirement/sources.csv). See [original data preparation](../retirement/README.md) for the pinned SWE-bench Verified archive. All 11 runs share 500 issues. A success is an archived resolution. No models were trained or run here.

* pairs.csv covers all 55 unordered pairs. A has the larger total, with ties in input order. Net and disagreement are counts. The last column assumes the chooser makes the same error fraction in both directions on discordant issues, with no switching cost. Expected gain over A is B_only minus error times disagree.
* trio.csv gives the observed eight cells for the first tied pair in sorted output plus the remaining run nearest in total. This is a post hoc illustration. Read bits in column order.
* compatible.csv varies the triple intersection t with all three pair tables fixed. Once t is set, subtract it from each pair intersection to get exact doubles. Subtract the relevant doubles and t from each marginal to get singletons. The remainder is the empty cell. Each unit increase in t therefore adds one to odd-parity cells and removes one from even-parity cells. Testing 0 through 500 exhausts every integer table. Only t=329 is observed. Bounds describe missing information, not sampling uncertainty.

The union is hindsight coverage, not a realizable routing score. These runs are separate systems, not a controlled comparison of post-training methods. The original OPD student example in the article uses published marginal rates only.
