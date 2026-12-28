# One spare task per project changed a twelve-task pilot

[English research note](https://www.nthpeak.tech/blog/ai-data-provider-pilot#second-choice) · [中文](https://www.nthpeak.tech/zh/blog/ai-data-provider-pilot#second-choice) · [Source notes](sources.md) · [Buyer worksheet](pilot-log.csv)

In 11 archived SWE-bench Verified submissions on the same 500 issues, choose a screening run A and a different scoring run B. Deliver one issue per repository. Replacing a uniform draw with a preference for an A success from two distinct candidates raises the issue-weighted expected score for B from 71.33% to 83.84%, averaging the 110 ordered pairs equally. The difference is 12.515357 percentage points before rounding. These pairs share runs. There are 55 unordered pairs, each with the same two-choice lift in both directions. This is a hypothetical selection rule, not an observation about a data vendor. No models were rerun.

## Reproduce locally

Use Python 3.10+ with assertions enabled. Run in a disposable copy of this folder because analyze.py and controls.py regenerate the result CSVs. The checks use only the standard library, with no network access.

    python3 analyze.py | diff -u summary.txt -
    python3 check.py | diff -u checks.txt -
    python3 controls.py | diff -u controls.txt -

To reconstruct the inputs, run the [pinned fetcher](../retirement/fetch.py) from its own directory. Return here and run the following. Retain the neighboring swebench and retirement directories.

    python3 build.py ../retirement/raw
    python3 analyze.py
    python3 check.py
    python3 controls.py ../retirement/raw

[Counts](counts.csv) has 110 × 12 joint tables. The columns after the repository are neither, B only, A only and both. [Strata](strata.csv) gives the frequencies of full 11-run binary patterns by repository. These small aggregated tables contain no patch or task content. [Results](results.csv) stores all 440 scenarios with design means, chance of at least 400 weighted points out of 500 and changes in percentage points. See [controls.csv](controls.csv) for the exact expected two-choice shift under three permutations and on the observed labels.

For each project with n issues, a screening successes and d = min(n,k), choose a uniform subset of d. Select uniformly among screening successes if any exist, otherwise uniformly among the d. Projects are independent draws. The probability of no screening success is C(n−a,d)/C(n,d). Conditional on either class, symmetry makes the retained issue uniform in that class. Multiply B's conditional success rates by the class probabilities. Each project contributes n points if the chosen issue was resolved by B, zero otherwise. Project weighting by n is unbiased for the full 500-issue B score only under the uniform baseline or other designs with suitable cancellation. No pre-screening is needed to get a high false clearance probability with such concentrated weights.

For k=2, the within-project shift is (n z − a b)/(n(n−1)), where b is B's success count and z is joint success. Singleton projects contribute zero shift. check.py counts ordered win/loss switches and explicitly enumerates all 4,096 project outcome vectors for each of the 220 one- and two-choice scenarios. controls.py reconstructs every joint table from strata.csv and independently sums all hypergeometric masses. A failure-weight polynomial cross-checks all 440 threshold probabilities. Printed values are rounded to six decimal places.

For the label-shuffle controls, hold B fixed, permute A within each block and retain the original selection rule over the entire project. Blocks are project alone, project × binned other successes (0–2, 3–5, 6–8, 9), or project × exact number of other successes. For each block g the expected overlap equals a_g b_g / n_g. Sum those expectations in place of z. The expected number of changed A labels is the sum of 2 a_g (n_g − a_g) / n_g. These are exact permutation means, not significance tests. Sparse blocks constrain the shuffle. Other systems may share harness, training exposure and grader errors. Their agreement is a proxy, not an intrinsic difficulty measurement.

The empty [selection log](pilot-log.csv) separates the initial draw and any replacement. Keep it private when populated. Freeze the eligible inventory, record original outcomes even on failed starts, and do not disclose private task answers in shared copies.

The last two lines of controls.txt group the 55 unordered pairs by the first token in each archived model name. The only repeated prefixes are four Claude runs and two GPT runs. This is a descriptive split, not an attribution of who submitted a run or a controlled comparison across vendors. We keep the 500 issues fixed throughout, with no resampling to a hypothetical population of new tasks.
