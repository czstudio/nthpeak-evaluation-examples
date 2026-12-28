# Reading notes · 研究资料

仅第一项提供数字。其余按论文摘要、项目和方法文档核对适用范围。

- [SWE-CoWork v1 图 8a、§6.3.4 的需求交叉表，图 8b 和附录的线程定义。唯一实测数值来源。](https://arxiv.org/abs/2611.20218)

- [NL2Repo-Pro 将多项功能挂到一个仓库。按需求汇总会给大项目更高权重。](https://arxiv.org/abs/2611.38050v5)

- [NL2Repo-Pro 项目说明提供从规格映射到执行判定的例子。关联键需能回到单项要求。](https://github.com/TokenWave-AI/NL2Repo-Pro)

- [NL2Repo-Bench 从已有规格开始，交接时重建清单的成本不能直接套用。](https://arxiv.org/abs/2512.12730)

- [Workflow-GYM 以最终产物验收，交接声明与可检测状态应分列。](https://arxiv.org/abs/2606.11042)

- [DeepSWE 长时程任务提示执行分钟数和需求数量要分开记录。](https://arxiv.org/abs/2607.07946)

- [SWE-Bench Pro V2 关注评测质量。冻结判定后才能隔离报告标签的作用。](https://arxiv.org/abs/2610.24206)

- [Terminal-Bench 的终端任务与本文的需求单元不同。一次任务可产生多个相关观测。](https://arxiv.org/abs/2601.11868)

- [CodeEditorBench 编辑目标通常已给定，不能据此假设遗漏项天然可见。](https://arxiv.org/abs/2404.03543)

- [SWE-bench 的仓库问题是复核时可见的独立需求来源之一。](https://arxiv.org/abs/2310.06770)

- [EvalPlus 通过新增测试暴露先前遗漏的行为。测试通过不能覆盖整份自然语言要求。](https://arxiv.org/abs/2305.01210)

- [HumanEval 多次采样关注候选覆盖。本稿的样本是不同需求，不是同题重试。](https://arxiv.org/abs/2107.03374)

- [SWE-agent 研究接口影响。把完整台账展示给智能体可能改变交付，需另做干预实验。](https://arxiv.org/abs/2405.15793)

- [ArtifactsBench 涉及交互和视觉质量。多维评价未必能压成一个测试比特。](https://arxiv.org/abs/2507.04952)

- [OSWorld 的状态检查说明复核环境也要冻结。重置前后的结果不宜混算。](https://arxiv.org/abs/2404.07972)

- [NIST 的验收抽样定义。按失败数最大化设计的优先队列不能给总体无偏估计。](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc21.htm)

- [NIST 的单次与多次方案。计算假设固定预算，不在第一次失败后停止。](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm)

- [NIST 的验收特性曲线关注整批接收概率。本文只求检出数量的期望。](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc23.htm)

- [Fraction 用精确分数比较队列和成本，避免临界值被提前舍入。](https://docs.python.org/3/library/fractions.html)

- [pytest 的节点选择方式可用于保存可复核测试定位符。](https://docs.pytest.org/en/stable/how-to/usage.html)

- [pytest fixture 的作用域可能让多项测试共享准备成本，等成本只是假设。](https://docs.pytest.org/en/stable/how-to/fixtures.html)

- [pytest 参数化会从一个函数生成多项测试，不能按函数名去重统计需求。](https://docs.pytest.org/en/stable/how-to/parametrize.html)
