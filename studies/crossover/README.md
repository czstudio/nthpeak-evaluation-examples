# Why Flat Pass Rates Can Hide Joint Upgrade Failures in RL Environment Pilots

[English](https://www.nthpeak.tech/blog/choosing-an-rl-environment-partner#joint-upgrades) · [中文](https://www.nthpeak.tech/zh/blog/choosing-an-rl-environment-partner#joint-upgrades) · [Sources](reading.md)

These are synthetic task outcomes. No vendor, model, image or grading program was run. Use CPython 3.10+ with assertions enabled. Run these commands in this folder to regenerate the tables and check them independently.

```sh
python3 replay.py
python3 verify.py
```

- In replays.csv each row holds a fixed task's four pass flags in the order baseline, image update alone, grader update alone, both. Contrast is both minus image alone minus grader alone plus baseline. Only 1110 counts as a joint-only failure. It identifies a case for investigation and does not establish causation.
- In alignments.csv each of the four columns may fail any pair of the twelve labeled tasks. Fixing the fourth column leaves 66 cubed assignments. Allowing all four columns to vary multiplies each count by 66. The counts have no production frequency interpretation.
- In bounds.csv lower and upper are the least and greatest possible numbers of joint-only failures with the given common failure count. Align all failures for zero. Align the first three columns, then put as many joint failures as possible outside their shared failure set for the maximum.
- verify.py independently enumerates 287,496 assignments with a fixed failed pair. For each of 88 combinations of task count n and failures d, it verifies every binomial moment. Pick j of the d joint failures to survive all three other builds. Each build's failure set can then be selected in C(n−j,d) ways. This gives C(d,j) × C(n−j,d)³ weighted subsets across all assignments.

中文。每行是同一任务在旧版、只换镜像、只换评分器、两者都换时的通过标记。1110 代表只有联合升级才失败。所有记录均为合成数据，不能据此推断任何供应商的故障率。先运行 replay.py 重建三个表，再运行 verify.py 独立核验。每个任务在不同版本之间必须使用同一个标识。
