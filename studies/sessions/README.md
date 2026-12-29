# How independent are repeated RL environment tests?

Continue https://www.nthpeak.tech/blog/harbor-format-rl-environments-guide. Run `python3 sessions.py`, then `python3 verify.py` in this directory using CPython 3.10+ with assertions. The first command replaces sessions.csv and budget.csv. [Reading notes](reading.md).

This is an exact probability model with illustrative rates and costs. No Harbor container, vendor or agent was tested. A boot means an independent session reset. A bad boot makes every test in that session fail, with probability q. On good boots, each test fails independently with probability p = (.01−q)/(1−q). We use fixed, preassigned runs with at least one per session. Every scheduled test fails with marginal probability 1%. No retries or early stopping. For B boots and N total runs the all-pass probability is (1−q)^B(1−p)^N. Repeating tests inside a session helps with residual faults but cannot resample a frozen session state.

The accompanying table shows sessions.csv, fixed 300 runs. iid_detect is q=0, split_detect is q=.005, session_detect is q=.01. session_upper_95 is the exact one-sided 95% frequentist upper confidence bound on a pure boot fault probability after zero failures in B independent sessions. This bound varies the unknown probability, unlike the 1% sensitivity example.

A separate budget experiment spends 3600 seconds serially at 60 seconds per boot and 10 seconds per run. N=360−6B and B ranges 1 to 51. Try all 101 integer basis-point values of q from 0 to 100. Best detection uses one boot through 85 bp and 51 from 86 bp. The continuous switch follows from log all-pass slope 7 log(1−q) − 6 log(.99) = 0. Minimize the largest gap to the best detection at each q over the grid: 27 boots, 198 runs, worst gap 16.33867 percentage points. Neither this choice nor rates generalize beyond the declared model. verify.py checks all 5,151 rows independently in log space.

中文。每次启动独立抽取环境状态。坏状态会使本次启动中的所有测试失败。模型固定每次测试的边际失败率，不是实测数据。运行 sessions.py 和 verify.py 可复算所有方案。
