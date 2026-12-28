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

## How far can pairwise independence take us?

[English analysis](https://www.nthpeak.tech/blog/coding-agent-evaluation-startup-failures#same-pairs) · [中文分析](https://www.nthpeak.tech/zh/blog/coding-agent-evaluation-startup-failures#same-pairs)

Run in this directory using Python 3.10+ with assertions enabled.

```sh
python3 bounds.py
python3 paired_logs.py
python3 certify.py
# Optional cross-check in an environment with SciPy
python3 independent.py
```

In nights.csv, rows are synthetic, not dated measurements. A one means that the image failed, losing all ten scheduled tasks. Draw a row uniformly within a scenario. Every pair has probabilities (529,46,46,4)/625 in binary order. In A all 45 pairs fail on the same four nights. In B each pair gets its own four. With at least 81 results required, A misses 4 meetings and B misses 180. At 80 the counts are 4 and 0.

In bounds.csv, order d fixes every joint outage probability through order d at (2/25)^j for j specified images. Threshold t counts failed images, not tasks. Risk is the extremal probability of losing at least t images. iid is the independent reference. Columns p0 through p10 give one attaining distribution on the count K. Given K, choose a uniform K-subset. Joint outage probabilities imply the full marginal tables by inclusion-exclusion.

To check optimality read certificates.csv by (order,threshold,bound). Evaluate q(k) = sum c_i k^i at integers 0 to 10. For low it lies below or on the event indicator, for high above or on it. Its expectation under the binomial reference equals risk. Every admissible distribution has the same expectations for polynomials through degree d. This proves the bounds without trusting the optimizing code. The subset check uses a superset sum over 1,024 bit masks. Optional SciPy checks use an absolute probability tolerance of 1e-8, too coarse to distinguish some high-order endpoints. Exact certificates distinguish them.

这些是构造日志。每个镜像带十个任务，1 表示故障。按场景分组，统计 missing_tasks 至少为 20 的行数，再将条件改成大于 20。两个门槛对应不同的采购选择。bounds.csv 的 threshold 以镜像计，风险与权重均为精确分数。certificates.csv 的多项式系数按幂次升序保存。模型没有估计真实平台的故障概率。

The optional check used scipy.optimize.linprog with HiGHS in SciPy 1.13.1. Primal and dual feasibility tolerances were 1e-10. Run it after bounds.py.
