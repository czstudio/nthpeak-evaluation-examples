# What fails together in an overnight agent evaluation?

Suppose you launch 100 coding tasks. You need at least 81 results by morning. Each task starts with probability 92%. Is that enough?

It depends on how many tasks one outage can take down. Here are three hypothetical configurations with the same expected loss of eight tasks. Every task that starts is assumed to finish on time.

| Tasks per dependency | Independent dependencies | All 100 start | At least 20 missing |
|---|---:|---:|---:|
| 1 | 100 | 0.0239% | 0.0116% |
| 10 | 10 | 43.4388% | 18.7882% |
| 100 | 1 | 92% | 8% |

The ten-image setup is more likely to produce a perfect demo than the independent setup. It is also much more likely to lose twenty or more results. Sharing everything reduces the chance of crossing that particular threshold again, but now a single outage costs the whole run. Pick your loss threshold before choosing a configuration.

## Try your own task counts

Use Python 3.10+ in this directory. Each number represents the count of tasks depending on a single image, worker pool or other shared resource. Keep operational identifiers private.

```sh
python3 startup.py 10 10 10 10 10 10 10 10 10 10
python3 startup.py 40 20 15 10 10 5 --outage 0.08 --threshold 20
python3 -m unittest test_startup
```

The second example changes only the grouping. Its two largest groups can each derail the review on their own. The model treats groups as disjoint. If two images depend on the same unavailable registry, treating the two images as independent would miss the common outage.

## How to check the numbers

For equal groups of size g, the number lost is g times a binomial variable with 100/g trials and outage probability 0.08. For ten groups, losing at least twenty tasks means losing at least two groups. The probability is 1 − 0.92¹⁰ − 10 × 0.08 × 0.92⁹.

[table.py](table.py) enumerates the binomial probabilities for [72 combinations of group size and loss threshold](risks.csv). [startup.py](startup.py) instead updates a distribution over missing tasks. Each group of size g either leaves the count alone or increases it by g. The tests compare the two calculations and check an unequal split by hand.

## What to measure before using this model

Log the batch, task, dependency, first launch outcome, retry outcome and time to recovery separately. Compare failures on the same night, including successful launches in the denominator. Try launching a trivial command before the agent starts. This helps separate setup problems from task difficulty. A cold image pull and a warm start can have different behavior.

The 8% outage rate is invented. No supplier, model or production incident was measured. There are no retries, repairs, overlapping dependencies or partial outages in the calculation. The [SWE-bench evaluation guide](https://www.swebench.com/SWE-bench/guides/evaluation/) describes the role of Docker images. [Nth Peak’s environment cost study](https://www.nthpeak.tech/blog/rl-environment-cost) analyzes a separate set of recorded API calls. Neither source supplies this example’s failure probability.
