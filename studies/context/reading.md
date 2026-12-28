# 候选池与检索预算 · 研究资料

按项目文档、论文摘要和评分代码核对研究范围。只有 HotpotQA 的固定开发集进入计算。未把相关论文的模型成绩拼入本实验。

- [HotpotQA 数据入口，区分给定候选池与全库检索](https://hotpotqa.github.io/)

- [Yang 等，支持事实以标题和句号标注，本文仅保留标题层级](https://aclanthology.org/D18-1259/)

- [官方项目和版本说明，下载镜像另列在 README](https://github.com/hotpotqa/hotpot)

- [官方评分用句子集合，本文不能对照官方榜单](https://raw.githubusercontent.com/hotpotqa/hotpot/master/hotpot_evaluate_v1.py)

- [衍生数据同许可共享](https://creativecommons.org/licenses/by-sa/4.0/)

- [ALCE 将回答与引用分开，本文在上游再切一刀](https://aclanthology.org/2023.emnlp-main.398/)

- [Lost in the Middle 改变材料位置，本篇反序仅打破同分](https://arxiv.org/abs/2307.03172)

- [FEVER 的证据集合与结论区分，标注集合不保证唯一](https://arxiv.org/abs/1803.05355)

- [FActScore 核查生成的原子主张，不能由标题覆盖推出](https://arxiv.org/abs/2305.14251)

- [RULER 的长上下文多步任务区别于只找两段](https://arxiv.org/abs/2404.06654)

- [Chain-of-Note 的噪声处理涉及生成器，这里不测试](https://arxiv.org/abs/2311.09210)

- [BEIR 跨域难度提醒，不能用百科检索推断企业表现](https://arxiv.org/abs/2104.08663)

- [多跳问题可有捷径，找全标注不等于必须读完](https://arxiv.org/abs/2011.01060)

- [Self-RAG 可动态决定是否检索，这里固定名额](https://arxiv.org/abs/2310.11511)

- [主动检索会改变查询，本篇只计算一次排序](https://arxiv.org/abs/2305.06983)

- [无关上下文对阅读的影响需要另一项实验](https://arxiv.org/abs/2302.00093)

- [DPR 使用学习的稠密表示，本文为可手算词项对照](https://arxiv.org/abs/2004.04906)

- [RAG 的来源检索与答案生成分别受限](https://arxiv.org/abs/2005.11401)

- [L-Eval 长输入任务和评判策略，不用于推算本篇成功率](https://arxiv.org/abs/2307.11088)

- [LongBench 涵盖多任务多语言，本站双语解读同一英文数据](https://arxiv.org/abs/2308.14508)

- [Multi-Meta-RAG 使用元数据筛选，标题加权不等同于过滤](https://arxiv.org/abs/2406.13213)

- [HyDE 先写假设文档，本篇没有查询扩展](https://arxiv.org/abs/2212.10496)

- [LongLLMLingua 的压缩预算与段落个数须区分](https://arxiv.org/abs/2310.06839)

- [LongBench v2 原图背景，不能用本篇估算长文推理能力](https://arxiv.org/abs/2412.15204)

- [RETRO 训练时利用检索，与这里的静态词表打分不同](https://arxiv.org/abs/2112.04426)

- [Python 正则字符类和小写处理的复算口径](https://docs.python.org/3/library/re.html)

- [组合枚举和不重复取样](https://docs.python.org/3/library/itertools.html)

- [超几何分布，核对有限总体不放回抽取的公式](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.hypergeom.html)
