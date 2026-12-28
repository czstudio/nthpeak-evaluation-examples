# SWE-bench Verified · 区间没有碰到零，为什么交换标签却得到 p = 0.469？

[English](README.md) · [阅读全文](https://www.nthpeak.tech/zh/blog/swe-bench-verified-repository-weighting)

在 SWE-bench Verified 上，MiniMax M2.5 high 和 Gemini 3 Flash high 都解出了 500 题中的 379 题。逐仓等权，MiniMax 领先 5.115 个百分点，配对重采样的中央 95% 区间是 +0.75 至 +9.21。看到结果后删去 Seaborn，分差变成 −3.51，区间为 −8.28 至 +0.96。这只能说明结果敏感，不能作为删题理由。

把 Seaborn 那两道题的答卷盖住模型名。一道题只有一个模型答对。另一道也是。现在揭开名字，两次赢家恰好相同。假设每道分出胜负的题都独立掷一枚公平硬币决定赢家，两次都由 MiniMax 赢的概率是四分之一。允许任意一方连赢两次，概率就有一半。刚才的自助法里，连赢两次的概率却是百分之百，因为袋子里只有两张写着 MiniMax 的纸条。

把这个区别推广到全部 500 题。444 题结果相同，互换标签不影响分差。另 56 题各有两种方向。我们固定哪些题分出了胜负，也固定仓库和题量，只在每一道这样的题上独立交换系统名。这个零假设要求给定分歧题集合后，任意一组题互换模型名，胜负的联合分布都不变，比两个系统总体均分相等强得多。

逐仓等权时，一个有 n 道题的仓库每次独胜贡献正负 100/(12n) 个百分点。于是 Seaborn 的一次独胜值 4.167 个点，Django 的一次只值 0.036 个点。若同仓有 m 道分出胜负，其中 k 道归 MiniMax，这个仓库的净贡献就是 (2k−m)×100/(12n)。恰有 k 道归它的分配方式有 C(m,k) 种。把各仓的计数相乘，再把相同分差的计数合并，就无需逐一生成全部分配。

在 72,057,594,037,927,936 种等可能的分配里，33,797,938,373,060,038 种的绝对分差至少与观察值一样大。双侧 p 值为 0.4690。逐题等权时观察值就是零，所有分配都至少同样极端，p 值为 1。两者都不能证明模型等效。要谈等效，得先说明实际工作中多大差距可以忽略。

这两个计算各有一个值得怀疑的地方。重抽旧题学不到 Seaborn 上从没见过的失败。交换标签又假定同一类错误不会让一串题一起倒向某个模型。若两道题都靠同一个修复习惯取胜，一枚硬币可能比两枚更贴近事实。这份公开成绩单没有足够的信息替我们做这个选择。下一次评测应在不知道模型名和胜负时，预先按共享故障原因分组并确定交换单位。

## 复算

在本目录使用 Python 3.10 以上版本，无需额外依赖。第一行可离线运行。后两行下载固定版本的公开成绩，按仓库配对重抽 20,000 次，种子 20261227。按升序取第 500 和 19,500 个值。没有重新运行模型，区间不涵盖重复运行或新仓库的波动。

```sh
python3 exact.py
python3 fetch.py
python3 paired.py raw
```

[Input](paired-counts.csv) · [Exact results, including 12 exploratory omissions](exact-results.csv) · [Bootstrap output](paired-results.txt) · [SWE-bench source](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified)

Nth Peak (2026). *Paired label swaps on SWE-bench Verified*. Cite the Git commit, the upstream revision and the weighting rule.
