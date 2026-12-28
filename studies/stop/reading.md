# 资料与方法边界

研究输入只有 Sierra Research 的九份历史文件。下列项目文档、论文摘要、统计资料和实现说明用于核对方法与外推边界。没有合并论文分数。

- [τ²-bench 的双控制评测，模拟用户也会影响结果](https://arxiv.org/abs/2506.07982)

- [τ-bench 的重复可靠性，区分次次通过和至少一次通过](https://arxiv.org/abs/2406.12045)

- [论文归档的文件结构，用 default 四次试验取齐三个领域](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final)

- [作者说明，旧版航空和零售任务后来修订，不能当现榜](https://raw.githubusercontent.com/sierra-research/tau2-bench/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final/README.md)

- [HumanEval 的 pass@k 以至少一次成功计题，不是逐行平均](https://arxiv.org/abs/2107.03374)

- [EvalPlus 说明判分覆盖也会改变通过率，这里固定已记录奖励](https://arxiv.org/abs/2305.01210)

- [LLM 评测综述用于区分指标和任务设置](https://arxiv.org/abs/2307.03109)

- [Shin 等分析自适应采样和停止造成的偏差，本文对有限档案直接计数](https://arxiv.org/abs/1902.00746)

- [SWE-agent 的环境和接口与对话模拟器不同，不能平移费用](https://arxiv.org/abs/2405.15793)

- [AgentBench 跨环境差异，保留分领域表](https://arxiv.org/abs/2308.03688)

- [NIST 比例区间，对照常用独立二项假设](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)

- [用有理数核对倒数平均和比例](https://docs.python.org/3/library/fractions.html)

- [排列不放回，保留每个试验列的身份](https://docs.python.org/3/library/itertools.html)

- [GDPval 的专家评价背景，文章已有原图，不将专家评分当二元奖励](https://arxiv.org/abs/2510.04374)

- [SWE-bench 的仓库任务和单次执行口径](https://arxiv.org/abs/2310.06770)

- [Self-Consistency 的候选聚合不同于正确即停](https://arxiv.org/abs/2203.11171)

- [推理预算的分配会随题目变化，调用次数不等于 token 成本](https://arxiv.org/abs/2408.03314)

- [Large Language Monkeys 区分覆盖和挑出答案的能力](https://arxiv.org/abs/2407.21787)

- [Reflexion 允许记忆影响下一轮，本研究完全重置](https://arxiv.org/abs/2303.11366)

- [Self-Refine 会把反馈带进下次生成，不能靠交换试验列模拟](https://arxiv.org/abs/2303.17651)

- [过程监督和最终奖励的判定时机不同](https://arxiv.org/abs/2305.20050)

- [训练验证器挑选输出与理想奖励可见假设的区别](https://arxiv.org/abs/2110.14168)

- [任务时长研究，不能把减少行数直接当成节省时间](https://arxiv.org/abs/2503.14499)

- [NIST 验收抽样的固定批次和风险](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm)

- [序贯抽样需要独立设计，不能逐行重复固定检验](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc26.htm)

- [二次抽样允许继续区间，本篇只看一次](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc24.htm)

- [把一类错误和检验功效放在同一设计里](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc23.htm)

- [置信序列和固定样本区间的保证不同](https://arxiv.org/abs/1810.08240)

- [可随时停止的推断需要另行校准](https://arxiv.org/abs/2210.01948)

- [超几何参数与无放回计数](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.hypergeom.html)
