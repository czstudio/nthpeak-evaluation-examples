# Should the backup be the highest-scoring agent?

Nth Peak · [English](https://www.nthpeak.tech/blog/pass-at-k-agent-reliability#second-agent) · [中文](https://www.nthpeak.tech/zh/blog/pass-at-k-agent-reliability#second-agent)

Run `python3 replay.py` from this folder with Python 3.10+ to regenerate six output CSVs from patterns.csv and sources.csv. No remote calls. Optional: run `python3 extract.py /path/to/new/cache` first to retrieve about 210 MB of original files with curl. Use a fresh folder. It checks the task definitions across models, four distinct slots, seed identifiers, binary rewards and model identities. The data source is Sierra Research's [June 2025 paper archive](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final) under the [MIT license](LICENSE-Sierra). Per its README, 29 airline tasks and 114 retail tasks differ from later versions. These are historical results only. No current leaderboard claims.

We included all three agents with four-trial files explicitly labeled default for all three original domains, excluding base, workflow and other variants. Each used GPT-4.1-2025-04-14 as the simulated user. Short labels sonnet, gpt41 and o4mini follow the order of sources.csv in each domain. No new model was run. The headline is an exploratory comparison selected after reading results.

- patterns.csv gives frequencies of anonymous triples of masks. Bit j in each integer records reward one in trial j, with j=0 the least significant bit. No conversations or customer data.
- profiles.csv gives the within-agent histogram, pooled single-run rate, any success and all successes across four trials.
- pairs.csv counts first passes, failure then pass (rescued), pass then failure (spoiled) and their oracle union. Each row reuses a whole trial column across all tasks. Same-agent replay never uses the same trajectory twice.
- summary.csv averages over distinct ordered indices (12), and for different agents also all 16 or the four matching indices. rescue_given_miss is a ratio of pooled counts. Matching seed labels need not make simulated conversations identical.
- switch.csv compares switching with repeating for the same i,j. Wins, ties and losses compare total rescues by column pair. Omit results drop both positions containing the named trial index. The overlapping pairs are not independent experiments.
- strata.csv sums rescues and spoiled outcomes over 12 pairs grouped by the first agent's success count, including the replayed outcomes. These groups cannot be used as prospective labels. A second bit-count identity checks both counts.
- gate.csv assumes the primary is replaced with a fresh archived answer on a flag. The probability of a flag depends only on first-answer correctness, with catch and false alarm percentages held fixed across tasks and routes. These assumptions and the gate are hypothetical. Neither agent receives a transcript. The baseline is one attempt. Counted calls are entire second simulations, not tool calls or money.

No attempt here to infer future retry probabilities from four trials, roll back live actions, estimate grading errors, or compare vendor quality.

## What a gate's confusion matrix leaves out

Run `python3 sensitivity.py` for contrasts.csv and bounds.csv. For a task and its first trial i, the contrast is the alternative's number of successes minus the incumbent's over the other three slots. A single random flag on this first answer applies before the second slot is drawn and is shared by the two routing policies. The switch-minus-repeat gain in expected tasks is the sum of flag probabilities times contrasts divided by 12. Hold the mean flag probability fixed within first failures and first passes separately. A linear objective on a box with these two sum constraints is maximized by assigning probability one to the largest contrasts in each group, splitting a final slot if needed. Exchanging any weight from a lower to a higher coefficient cannot decrease the objective. Reverse the ordering for the minimum.

These are compatibility bounds for arbitrary slot-level propensities, including assignments chosen with hindsight. They do not describe a feasible detector or a confidence interval. The aggregate rates are constrained in expectation. At 80% catch and 10% false alarms on the retail Sonnet example, expected flagged counts are 77.6 of 97 and 35.9 of 359. The gate does not see the sampled second slot. Without this restriction the feasible range can differ.

Optional cross-check: after downloading the nine JSONs, run `python3 check.py /path/to/cache` with NumPy and SciPy. It constructs trial matrices directly, checks all 396 paired rows and solves 180 linear programs for the two endpoints of the 90 scenarios. No masks or histogram code are used by this checker.

[Original paper](https://arxiv.org/abs/2506.07982) · [Original τ-bench](https://arxiv.org/abs/2406.12045) · [Pass@k definition](https://arxiv.org/abs/2107.03374)

## Paired task resampling

Run `python3 bootstrap.py` to reproduce bootstrap.csv. With a perfect detector, each task contributes an integer difference in rescued outcomes over 12 ordered pairs. Its entire triple of four-run records stays together. For N tasks, convolve the empirical histogram with itself N times, counting all N^N ordered resamples with replacement, and divide sums by 12. Percentiles are the smallest values with cumulative mass at least 0.025 and 0.975. This is exact computation of a bootstrap distribution, not exact population coverage. It treats tasks as exchangeable independent draws and fixes the observed trials. It cannot account for shared templates, common trial effects, benchmark revisions or selection of this example. Nonpositive mass is not a p-value.
