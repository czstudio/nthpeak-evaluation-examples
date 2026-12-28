# Nth Peak research notes · 研究笔记

These 43 short calculations accompany the English and Chinese articles. They include arithmetic examples, finite enumerations and illustrative scenarios. They do not train models. Twenty-five longer studies have separate data and code linked below.

在本目录运行 `python3 check.py`，核对 43 个短算例及二十五项研究的主要结果。短算例和完整研究分列。验算使用已发布的数据，不会调用模型，也不会重新构建 Django。

Run `python3 check.py` from this directory with Python 3.10+ and the standard library. It works on a temporary copy. The check uses archived observations and does not repeat the historical Django run, launch LibreOffice or download upstream results. See each study for those steps.

[CSL JSON](notes.json) · [BibTeX](notes.bib) · [Index CSV](index.csv) · [Expected output](results.json)

| Example | English | 中文 | Extended study |
|---|---|---|---|
| [01.py](01.py) | [When two scientific reviewers disagree, check the denominator](https://www.nthpeak.tech/blog/adjudicating-scientific-evaluations) | [70% 和 83.3%，哪位评审算错了？](https://www.nthpeak.tech/zh/blog/adjudicating-scientific-evaluations) | [stop](../studies/stop) |
| [02.py](02.py) | [How to Compare AI Data Providers When 12 Tasks Beat 100](https://www.nthpeak.tech/blog/ai-data-provider-pilot) | [比较 AI 数据供应商，为什么我会先要 12 道题？](https://www.nthpeak.tech/zh/blog/ai-data-provider-pilot) | [preview](../studies/preview) |
| [03.py](03.py) | [A Four-Case Test for an RL Environment Vendor](https://www.nthpeak.tech/blog/ai-data-vendor-diligence-checklist) | [验收 RL 环境时，带上一份差一点就对的答案](https://www.nthpeak.tech/zh/blog/ai-data-vendor-diligence-checklist) |  |
| [04.py](04.py) | [Build or buy an AI evaluation set? Price the rework](https://www.nthpeak.tech/blog/build-or-buy-evaluation-data) | [报价 6,000 美元的评测集，怎么比自建还贵？](https://www.nthpeak.tech/zh/blog/build-or-buy-evaluation-data) | [rework](../studies/rework) |
| [05.py](05.py) | [How to test expert judgment in an AI dataset pilot](https://www.nthpeak.tech/blog/buying-agent-data) | [怎样知道标注员真的懂那条报销规定？](https://www.nthpeak.tech/zh/blog/buying-agent-data) |  |
| [06.py](06.py) | [How to audit a CAD train/test split by part family](https://www.nthpeak.tech/blog/cad-part-family-split) | [CAD 测试集去重之后，怎么还见过这张图？](https://www.nthpeak.tech/zh/blog/cad-part-family-split) |  |
| [07.py](07.py) | [Does the chart legend give away the answer?](https://www.nthpeak.tech/blog/chart-legend-leakage) | [抹掉图例里的答案，模型还会读图吗？](https://www.nthpeak.tech/zh/blog/chart-legend-leakage) | [precision](../studies/precision) |
| [08.py](08.py) | [Why a nominally fitting heat sink can fail a clearance check](https://www.nthpeak.tech/blog/chip-cooling) | [散热器明明还空着 0.4 毫米，为什么装配检查没过？](https://www.nthpeak.tech/zh/blog/chip-cooling) |  |
| [09.py](09.py) | [How to Compare RL Environment Vendors](https://www.nthpeak.tech/blog/choosing-an-rl-environment-partner) | [买 RL 环境之前，先问失败的那一晚谁来修](https://www.nthpeak.tech/zh/blog/choosing-an-rl-environment-partner) |  |
| [10.py](10.py) | [Which AI evaluation pipeline would you run overnight?](https://www.nthpeak.tech/blog/coding-agent-evaluation-startup-failures) | [同样有 92% 的任务能启动，你敢把哪一批留到明早？](https://www.nthpeak.tech/zh/blog/coding-agent-evaluation-startup-failures) |  |
| [11.py](11.py) | [When a coding agent passes every test but counts a retry twice](https://www.nthpeak.tech/blog/coding-agent-regression-tests) | [四个测试全过，为什么多记了十块钱？](https://www.nthpeak.tech/zh/blog/coding-agent-regression-tests) | [django](../studies/django) |
| [12.py](12.py) | [Acceptance sampling for AI datasets](https://www.nthpeak.tech/blog/dataset-acceptance-sampling) | [抽了 20 道题，一道坏题也没见到](https://www.nthpeak.tech/zh/blog/dataset-acceptance-sampling) | [acceptance](../studies/acceptance) |
| [13.py](13.py) | [How to grade an agent that exports the right total and the wrong rows](https://www.nthpeak.tech/blog/dataset-delivery) | [三行，合计 120。三份导出文件只有一份能交](https://www.nthpeak.tech/zh/blog/dataset-delivery) |  |
| [14.py](14.py) | [Eight correct out of ten. How precise is an 80% score?](https://www.nthpeak.tech/blog/eight-of-ten-wilson-interval) | [十次全过，能证明成功率超过八成吗？](https://www.nthpeak.tech/zh/blog/eight-of-ten-wilson-interval) | [looks](../studies/looks) |
| [15.py](15.py) | [The library passed 87% of its tests. Can you install it?](https://www.nthpeak.tech/blog/from-mmmu-to-swe-cowork) | [单测平均通过率 87.2%，150 个库里只有 7 个完整过关](https://www.nthpeak.tech/zh/blog/from-mmmu-to-swe-cowork) | [map](../studies/map) |
| [16.py](16.py) | [A four-column rights matrix for game repository purchases](https://www.nthpeak.tech/blog/game-asset-rights-matrix) | [游戏能随包运行，音乐文件能交给外包吗？](https://www.nthpeak.tech/zh/blog/game-asset-rights-matrix) |  |
| [17.py](17.py) | [What to request with a game patch that migrates old saves](https://www.nthpeak.tech/blog/game-patch-migration-kit) | [老玩家一觉醒来，矿场怎么变成了集市？](https://www.nthpeak.tech/zh/blog/game-patch-migration-kit) |  |
| [18.py](18.py) | [A unit-aware grader for chemistry answers](https://www.nthpeak.tech/blog/grader-calibration) | [删掉单位，判分器放过了一个千倍误差](https://www.nthpeak.tech/zh/blog/grader-calibration) |  |
| [19.py](19.py) | [Why an 80 mm CAD Edit Passes Pitch Checks and Fails DRC](https://www.nthpeak.tech/blog/harbor-cad-dxf-clearance-verifier) | [孔距改到 80 毫米，为什么板边又薄了一毫米？](https://www.nthpeak.tech/zh/blog/harbor-cad-dxf-clearance-verifier) |  |
| [20.py](20.py) | [Harbor-Format RL Environments: Spec, Oracle Gates, and Portability](https://www.nthpeak.tech/blog/harbor-format-rl-environments-guide) | [Harbor 环境能跑，拔掉网线再试一次](https://www.nthpeak.tech/zh/blog/harbor-format-rl-environments-guide) |  |
| [21.py](21.py) | [A citation can be accurate and still support the wrong answer](https://www.nthpeak.tech/blog/long-context-citation-audit) | [故意引错页码，为什么 24 次引用检查全过了？](https://www.nthpeak.tech/zh/blog/long-context-citation-audit) | [cite](../studies/cite) |
| [22.py](22.py) | [Long-Context AI Can Find the Right Sentence and Still Be Wrong](https://www.nthpeak.tech/blog/long-context-retrieval-evidence) | [买更长的上下文之前，先给模型加一页纸](https://www.nthpeak.tech/zh/blog/long-context-retrieval-evidence) | [context](../studies/context) |
| [23.py](23.py) | [Why Coding Agents Fail on Long Tasks Even When the Tests Pass](https://www.nthpeak.tech/blog/long-running-coding-agents) | [多给编程智能体一小时，它能看见弹窗吗？](https://www.nthpeak.tech/zh/blog/long-running-coding-agents) |  |
| [24.py](24.py) | [Paired evaluation of model accuracy](https://www.nthpeak.tech/blog/paired-model-evaluation) | [模型升级后准确率没变，四成题的判决却换了](https://www.nthpeak.tech/zh/blog/paired-model-evaluation) | [verdict](../studies/verdict) |
| [25.py](25.py) | [Pass@k for AI agents with the same 25% success rate](https://www.nthpeak.tech/blog/pass-at-k-agent-reliability) | [同样 25% 的成功率，重试四次能救回多少任务？](https://www.nthpeak.tech/zh/blog/pass-at-k-agent-reliability) | [retry](../studies/retry) |
| [26.py](26.py) | [A fourfold area error can start with one diagram label](https://www.nthpeak.tech/blog/radius-diameter) | [都标着 12 厘米，两块扇形的面积差了四倍](https://www.nthpeak.tech/zh/blog/radius-diameter) |  |
| [27.py](27.py) | [When a physics answer is right but its time unit is wrong](https://www.nthpeak.tech/blog/replaying-experiments) | [半衰期是 3。请问是三秒，还是三分钟？](https://www.nthpeak.tech/zh/blog/replaying-experiments) |  |
| [28.py](28.py) | [How search budget inflates a research agent’s best score](https://www.nthpeak.tech/blog/research-agent-selection-bias) | [研究智能体试了 50 次，最好的那次值多少分？](https://www.nthpeak.tech/zh/blog/research-agent-selection-bias) | [search](../studies/search) |
| [29.py](29.py) | [The Economics of RL Environments After the First Run](https://www.nthpeak.tech/blog/rl-environment-cost) | [第九轮才回本的 RL 环境，第六轮就得重建](https://www.nthpeak.tech/zh/blog/rl-environment-cost) | [retirement](../studies/retirement) |
| [30.py](30.py) | [When a Better RLVR Training Signal Means a Worse Verifier](https://www.nthpeak.tech/blog/rlvr-verifier-errors) | [判分器放错了 2%，混合组却涨到近三倍](https://www.nthpeak.tech/zh/blog/rlvr-verifier-errors) | [credit](../studies/credit) |
| [31.py](31.py) | [How many independent recoveries are in a robot dataset?](https://www.nthpeak.tech/blog/robot-detours) | [一千条机器人动作里，有几次真的在救场？](https://www.nthpeak.tech/zh/blog/robot-detours) |  |
| [32.py](32.py) | [A save-game regression that a round-trip test misses](https://www.nthpeak.tech/blog/save-game-regression) | [存档读回来还是七枚金币。再开一次宝箱试试](https://www.nthpeak.tech/zh/blog/save-game-regression) |  |
| [33.py](33.py) | [Does a multimodal STEM question actually need its figure?](https://www.nthpeak.tech/blog/scientific-agent-data) | [这道读图题，拿走图还能答吗？](https://www.nthpeak.tech/zh/blog/scientific-agent-data) | [blind](../studies/blind) |
| [34.py](34.py) | [A replay record for scientific AI evaluations](https://www.nthpeak.tech/blog/scientific-replay-record) | [同一份数据，两台机器算出两个标准差](https://www.nthpeak.tech/zh/blog/scientific-replay-record) | [variance](../studies/variance) |
| [35.py](35.py) | [How to score numerical answers near zero](https://www.nthpeak.tech/blog/scoring-near-zero) | [从正一变成负一，判分器为什么还给满分？](https://www.nthpeak.tech/zh/blog/scoring-near-zero) | [units](../studies/units) |
| [36.py](36.py) | [Does Reinforcement Learning Forget Less Than SFT?](https://www.nthpeak.tech/blog/sft-rl-on-policy-distillation) | [老师改代码差了七倍，学生怎么学得差不多？](https://www.nthpeak.tech/zh/blog/sft-rl-on-policy-distillation) | [fork](../studies/fork) |
| [37.py](37.py) | [How to test a spreadsheet agent for unintended edits](https://www.nthpeak.tech/blog/spreadsheet-agent-side-effects) | [两份 Excel 都算出 60，把 5 改成 6 试试](https://www.nthpeak.tech/zh/blog/spreadsheet-agent-side-effects) | [sheet](../studies/sheet) |
| [38.py](38.py) | [Two Issues Can Flip a SWE-bench Verified Ranking](https://www.nthpeak.tech/blog/swe-bench-verified-repository-weighting) | [两份 SWE-bench 提交同得 379 分，两道绘图题如何改变排名？](https://www.nthpeak.tech/zh/blog/swe-bench-verified-repository-weighting) | [paired](../studies/paired) |
| [39.py](39.py) | [How Many Synthetic Examples Is One Expert Worth?](https://www.nthpeak.tech/blog/synthetic-data-expert-review) | [一个三事件漏洞，为什么十二条随机测试能抓住，换个生成器却抓不到？](https://www.nthpeak.tech/zh/blog/synthetic-data-expert-review) |  |
| [40.py](40.py) | [How to test a scientific agent’s FFT frequency estimate](https://www.nthpeak.tech/blog/terminal-spectrum) | [FFT 程序把编号当赫兹，居然过了九道题](https://www.nthpeak.tech/zh/blog/terminal-spectrum) | [tone](../studies/tone) |
| [41.py](41.py) | [A File Can Look Finished and Still Fail Handoff](https://www.nthpeak.tech/blog/the-last-save) | [桌面智能体跑三遍，谁来挑出能交的那份？](https://www.nthpeak.tech/zh/blog/the-last-save) | [pick](../studies/pick) |
| [42.py](42.py) | [The question that went missing at handoff](https://www.nthpeak.tech/blog/the-unfinished-handoff) | [代码写完了，那 153 条对话谁去接？](https://www.nthpeak.tech/zh/blog/the-unfinished-handoff) | [handoff](../studies/handoff) |
| [43.py](43.py) | [Whose Expertise Counts in a Benchmark Average?](https://www.nthpeak.tech/blog/whose-average) | [总分赢了五分，农业部为什么不同意采购？](https://www.nthpeak.tech/zh/blog/whose-average) | [mix](../studies/mix) |
