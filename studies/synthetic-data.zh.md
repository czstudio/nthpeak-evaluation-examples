# Nth Peak 合成评测研究数据表

[English](synthetic-data.md) · [数据字典与列名](https://www.nthpeak.tech/citations/studies.json) · [v1.22.1](https://github.com/czstudio/nthpeak-evaluation-examples/releases/tag/v1.22.1)

本文档为 [Nth Peak](https://www.nthpeak.tech/) `v1.22.1` 版本的配套数据集说明。完整仓库包含 9 项合成验证练习与 43 篇双语研究（其中部分研究分析外部公开数据），本卡片**仅覆盖其中 8 项合成研究产出的 14 个 CSV 文件**（`decay`、`sector`、`chemistry`、`fit`、`rights`、`triples`、`timegain`、`sessions`），合计 **7,215 行**。

这 14 张表均为用于检验编程 Agent 与 RL 环境评测设计的合成分析数据，涵盖判分容差、抽样策略、启动与运行预算分配以及收益的可行上下界。表中**不包含任何客户数据**，也**不包含真实模型运行记录**。

## 连跑 300 次，为什么还会漏掉启动故障？

假设一个 RL 环境每次启动时有 1% 的概率进入故障状态，各次启动相互独立。启动出错后，该会话内的每次运行都会失败，判分器也能检出每一次失败。启动正常时，所有运行都会通过。总共运行 300 次，检出故障的概率有多大？

- **1 次启动（运行 300 次）：** 检出概率为 **1%**（`0.01`）。
- **300 次独立启动（每次运行 1 次）：** 检出概率为 `1 − 0.99^300 ≈ 95.10%`。

这些概率由模型推导得出。`sessions.csv` 的最后一列 `session_upper_95` 回答了另一个问题。如果连续独立启动 `b` 次都没看到故障，真实的启动故障率可能有多高？精确的 95% 单侧置信上界为 `1 − 0.05^(1/b)`。只启动一次，上界为 95%。独立启动 300 次，上界降至约 0.99%。

先下载本例使用的版本。

```bash
git clone --branch v1.22.1 --single-branch --depth 1 https://github.com/czstudio/nthpeak-evaluation-examples.git && cd nthpeak-evaluation-examples
```

在仓库根目录直接读取已保存的 `session_detect` 数值（分别约为 `0.01` 与 `0.9510`，不重新计算）：

```bash
python3 -c "import csv; print([(r['boots'],r['session_detect']) for r in csv.DictReader(open('studies/sessions/sessions.csv')) if r['boots'] in ('1','300')])"
# [('1', '0.0100000000'), ('300', '0.9509591059')]
```

如需在仓库根目录从头重新计算并校验 `sessions` 研究的数据表，运行：

```bash
(cd studies/sessions && python3 sessions.py && python3 verify.py)
```

## 数据文件

| 研究及方法 | CSV | 行数 | 代码 |
|---|---|---:|---|
| [为什么单次会话内的重复测试会低估强化学习环境的启动风险](https://www.nthpeak.tech/zh/blog/harbor-format-rl-environments-guide#dataset-sessions) | [budget.csv](https://www.nthpeak.tech/research-data/v1.22.1/sessions/budget.csv) | 5,151 | [sessions](sessions/) |
| [为什么单次会话内的重复测试会低估强化学习环境的启动风险](https://www.nthpeak.tech/zh/blog/harbor-format-rl-environments-guide#dataset-sessions) | [sessions.csv](https://www.nthpeak.tech/research-data/v1.22.1/sessions/sessions.csv) | 8 | [sessions](sessions/) |
| [为什么汇总通过率会掩盖编程智能体的任务级时间增益](https://www.nthpeak.tech/zh/blog/long-running-coding-agents#dataset-timegain) | [gain_bounds.csv](https://www.nthpeak.tech/research-data/v1.22.1/timegain/gain_bounds.csv) | 33 | [timegain](timegain/) |
| [为什么汇总通过率会掩盖编程智能体的任务级时间增益](https://www.nthpeak.tech/zh/blog/long-running-coding-agents#dataset-timegain) | [witness.csv](https://www.nthpeak.tech/research-data/v1.22.1/timegain/witness.csv) | 800 | [timegain](timegain/) |
| [两两均衡的合成数据为何可能漏掉非相邻重试缺陷](https://www.nthpeak.tech/zh/blog/synthetic-data-expert-review#dataset-triples) | [batch.csv](https://www.nthpeak.tech/research-data/v1.22.1/triples/batch.csv) | 27 | [triples](triples/) |
| [两两均衡的合成数据为何可能漏掉非相邻重试缺陷](https://www.nthpeak.tech/zh/blog/synthetic-data-expert-review#dataset-triples) | [triples.csv](https://www.nthpeak.tech/research-data/v1.22.1/triples/triples.csv) | 108 | [triples](triples/) |
| [浅层盘点与全量遍历为何会得出相同的游戏资产缺失分布](https://www.nthpeak.tech/zh/blog/game-asset-rights-matrix#dataset-rights) | [coverage.csv](https://www.nthpeak.tech/research-data/v1.22.1/rights/coverage.csv) | 3 | [rights](rights/) |
| [浅层盘点与全量遍历为何会得出相同的游戏资产缺失分布](https://www.nthpeak.tech/zh/blog/game-asset-rights-matrix#dataset-rights) | [packages.csv](https://www.nthpeak.tech/research-data/v1.22.1/rights/packages.csv) | 64 | [rights](rights/) |
| [为什么按序配对会掩盖间隙失效](https://www.nthpeak.tech/zh/blog/chip-cooling#dataset-fit) | [clearance.csv](https://www.nthpeak.tech/research-data/v1.22.1/fit/clearance.csv) | 7 | [fit](fit/) |
| [为什么漏做单位归一化、提前舍入与二进制浮点数会破坏浓度打分器](https://www.nthpeak.tech/zh/blog/grader-calibration#dataset-chemistry) | [answers.csv](https://www.nthpeak.tech/research-data/v1.22.1/chemistry/answers.csv) | 964 | [chemistry](chemistry/) |
| [为什么漏做单位归一化、提前舍入与二进制浮点数会破坏浓度打分器](https://www.nthpeak.tech/zh/blog/grader-calibration#dataset-chemistry) | [grading.csv](https://www.nthpeak.tech/research-data/v1.22.1/chemistry/grading.csv) | 12 | [chemistry](chemistry/) |
| [半径还是直径？用有序签名审计视觉数学评测探针](https://www.nthpeak.tech/zh/blog/radius-diameter#dataset-sector) | [probes.csv](https://www.nthpeak.tech/research-data/v1.22.1/sector/probes.csv) | 15 | [sector](sector/) |
| [半径还是直径？用有序签名审计视觉数学评测探针](https://www.nthpeak.tech/zh/blog/radius-diameter#dataset-sector) | [rules.csv](https://www.nthpeak.tech/research-data/v1.22.1/sector/rules.csv) | 16 | [sector](sector/) |
| [为什么取整后的图表标签会让固定容差 AI 评测失准](https://www.nthpeak.tech/zh/blog/replaying-experiments#dataset-decay) | [intervals.csv](https://www.nthpeak.tech/research-data/v1.22.1/decay/intervals.csv) | 7 | [decay](decay/) |

## 解读限制

各表的每一行含义不同，可以是一档舍入步长、一对判定规则、一种预算分配方案，也可以是多项结果的汇总。请勿将各表拼成统一的训练集或评测集。

多张表按设计包含重复结构或汇总结果。例如 `answers.csv` 的 964 行由 241 个网格点 × 4 种单位写法构成；`triples.csv` 的 108 行为题组-轨迹归属记录，27 条不同轨迹各出现在 4 个题组中；`packages.csv` 的 64 种开关组合也可能映射到相同资产集合。此外，`grading.csv` 与 `coverage.csv` 为汇总表，因此 7,215 行不应理解为独立样本数。

在线目录包含其他研究。筛选 `data.version == "v1.22.1"` 且 `data.origin == "synthetic"` 的条目。每个文件均列出下载地址、行数、列名及中英文说明。发布归档中保留了本文使用的 CSV 文件。
