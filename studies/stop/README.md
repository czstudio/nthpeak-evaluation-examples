# What is the pass rate if you stop at the first pass?

[English](https://www.nthpeak.tech/blog/adjudicating-scientific-evaluations#stop-at-one) · [中文](https://www.nthpeak.tech/zh/blog/adjudicating-scientific-evaluations#stop-at-one)

A counterfactual replay of the [June 2025 τ²-bench results](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final) by Sierra Research, MIT license in LICENSE-Sierra. The paper archive predates changes to 29 airline and 114 retail tasks. No live models or new conversations. We use the same outcomes as [the retry study](../retry), now asking how a stop rule changes the denominator. We assume immediate, error-free access to recorded binary rewards and fresh resets with no feedback. This is a simulated policy, not the paper's protocol or evidence about current vendors.

## Replay with standard-library Python 3.10+

Run `python3 -B replay.py`, `python3 -B audit.py`, then `python3 -B check.py` here. To reconstruct patterns.csv and sources.csv first, optionally run `python3 -B extract.py /path/to/cache` with curl and about 210 MB of storage. Each domain has three default agents (Sonnet 3.7, GPT-4.1, o4-mini) with GPT-4.1 as the user simulator. File names and versioned URLs in sources.csv. For each anonymous triple of masks in patterns.csv, bit j indicates reward one in trial j. Multiply by tasks to expand the histogram. A total of 278 tasks × 3 agents × 4 trials. The all domain gives each task equal weight before stopping.

- orders.csv replays every ordered subset of k=1…4 distinct trial columns. Use one common order across tasks, not separate permutations. p0123 is file trial index order, not a claim about execution time. atj counts first successes at position j. never includes tasks without a success by k. For each task let L be the number of rows retained, Y indicate at least one pass. First is the fraction passing immediately, pooled = ΣY/ΣL, macro = mean(Y/L), done = mean(Y). Rates in percent.
- summary.csv stacks orders for each cap, weighting every retained row equally in stacked. mean_pooled averages order-specific ratios. saved measures omitted slots relative to k runs per task. Neither savings in time nor independent observations. check.py reconstructs the counts and macro via combinations of losing slots. exposure.csv shows task and row weights at cap four under uniform global orders.
- hazards.csv shows the remaining and unconditional slot populations in p0123. In the Sonnet panel, 531 rows survive with 220 passes. Of the 581 unobserved slots, 464 passed. We know this only because the full archive exists.
- audit.csv simulates a design for that one panel. Choose one fixed sample size m before observation. Draw m of 581 omitted slots uniformly without replacement, regardless of task. Infer the share of the 1,112 fixed slots passing, not future performance. At least 60% needs 668 passes so the null has at most 447 omitted passes. critical is the smallest x with P(X≥x | K=447) ≤ 0.05, X hypergeometric. Larger K stochastically increases X. A cutoff m+1 never certifies. size_pct is the boundary null probability, power_pct uses the known 464 omitted passes. sd_pp is the design SD in percentage points of (220 + 581X/m)/1112. A separate lower-tail sum checks cutoffs and power. This exploratory threshold and agent were selected on the archived data. The table is not valid for repeated peeking.

## Controls

Run `python3 -B compare.py` after audit.py. deletion.csv samples the same number of slots as the p0123 stopped log uniformly from the full panel. random_cdf is the chance of at most the observed number of passes under uniform deletion, not a significance test of the policy. compare.csv contrasts the conditional audit with a fresh simple random sample from the entire panel at the same total slot count, using null maximum 667 for the latter. The fresh sample need not cover every task or reveal which tasks could eventually succeed. These are different information sets. Trial costs need not be equal in practice.

[Reading notes](reading.md). A new run on a changing system need not recover the result of an omitted fixed slot. Use the finite audit only for a defined roster of reproducible slots or sealed existing outputs.

## Column shuffle

`python3 -B shuffle.py` computes the exact ratio of expected passes to expected runs after independently permuting task identities within each trial column, either separately per domain or across all tasks. For a stratum of n tasks and f_j failures in column j, the expected remaining count after j trials is n times the product of f_i/n through j. Sum the first four at-risk counts for expected runs. This is not the mean of simulated ratios. It destroys matching, including shared difficulty, and does not identify a causal effect of any specific task property. Order p0123 only.

After downloading the inputs, `python3 -B source_check.py /path/to/cache` takes a second path through all nine files, checks trial totals, and reconstructs the joint three-agent mask counts from binary strings.
