# 80 道题都分不清的两种时区错误

这是虚构的报销规则测试，未对任何供应商或真人评分。默认所有其他条件满足。金额严格超过 500 美元才需要审批。审批时间严格早于 2027-01-01 00:00 UTC 时计入，等于或晚于截止时暂缓，缺失则索要证据。收据时间不影响判定。I、H、A 分别表示计入、暂缓、索要证据。

运行 `python3 design.py`、`python3 design.py --wide`、`python3 check.py`。Python 3.10+ 标准库。输入是四个金额、两种收据时间与审批时间的笛卡尔积。窄表以零点前后半小时、恰好零点和三种 UTC 偏移，加一个缺失状态组成 80 行。宽表增加前后 90 分钟，合计 128 行。所有抽样按行均匀不放回。

**两种任务。** 从 10 种预设错误中排除每一种，只需 3 道设计好的题。要把正确规则和十种错误彼此一一区分，窄表上没有解。忽略时区和反向使用偏移会产生完全相同的决策。宽表上最少需要 6 道。比如 2026-12-31 23:30+01:00，实际为 UTC 22:30。照字面比较仍在截止前，错把偏移加上去则到了次日 00:30。这个例子只在需要审批的金额下有效。

12 行随机样本排除全部十种错误的机会在窄表为 15.12%，宽表为 4.30%。新增行让题库有能力辨认先前无法区分的错误，同时稀释了部分关键题。不要把合成分布的检出概率当成真实专家准确率。错误规则集合有限且已知，能通过这三题的未知实现仍可能犯别的错误。

# Two time-zone mistakes that agree on every one of 80 cases

This fictional expense policy requires approval only above USD 500. Approvals must precede midnight UTC on January 1, 2027. A missing approval timestamp triggers a request for evidence if approval is required. An irrelevant receipt timestamp acts as a distractor. I means include, H means hold and A means ask. No real supplier, expert or model was evaluated.

Run the three commands above. The scripts enumerate a narrow and a wider grid and count uniformly sampled panels without replacement. The ten alternative decision rules are explicit hypotheses. Three designed cases separate the intended rule from each alternative. To identify which rule generated a response pattern, even the entire 80-row grid fails. Ignoring the offset and applying it with the wrong sign coincide. Adding timestamps 90 minutes before and after the cutoff makes all eleven rules distinguishable in six designed cases. Diagnostic coverage applies only to this closed list. It cannot establish expertise or estimate a population error rate.

## Reproduction and scope

Run `python3 replay.py`, `python3 check.py`, `python3 distance.py`, `python3 families.py` from this directory with Python 3.10+ and assertions enabled. replay.py builds both grids and checks every intended decision with SQLite. check.py verifies counts by inclusion-exclusion and searches for minimum noiseless panels. Optional `python3 optimize.py` uses NumPy and SciPy with HiGHS to find witnesses. Equally small solutions may differ. [Reading notes](reading.md) · [English article](https://www.nthpeak.tech/blog/buying-agent-data#three-cases) · [中文](https://www.nthpeak.tech/zh/blog/buying-agent-data#three-cases)

- cases.csv and wide-cases.csv are the two pools. Integer IDs are local to each pool. The cutoff is fixed at 2027-01-01 00:00 UTC. Approval times are fixed offsets. All non-approval conditions are satisfied.
- power.csv and wide-power.csv enumerate subsets by number of draws. Panels contain distinct row IDs. Sample uniformly without replacement. Each count is exact. Decimal probabilities are rounded displays. A diagnostic hit means that the two rules disagree somewhere on the selected rows. Ten hits against the contract are required to screen. All 55 pairwise comparisons must be hit to identify a rule.
- panels.csv gives minimum sizes and witnesses. signatures.csv lists the corresponding decision strings. Hamming distance counts unequal positions. Distance three corrects one arbitrary substitution for the specified comparison goal. The script checks both lower bounds and all single substitutions, including an unchanged baseline per source rule. One row cannot be used twice. The rules are fixed throughout a panel.
- families.csv groups rows by amount and approval token. Receipt variants can be wrong together. The full grid has only two affected families for missing_include. A single arbitrary family-level fault defeats a universal guarantee even on the full grid.
- Public examples are diagnostic controls. Keep them out of private holdouts. No claim about expert prevalence, vendor quality, real accounting requirements or genuine model behavior follows from them.

Run `python3 exercise.py` to create exercise.csv and key.csv. Choose one panel at a time. They share records and their keys are public. The exercise reorders each panel. Match back to the wide grid by ID in the key before comparing signatures. Use the paper policy from the opening paragraph, record the decisive field and explain the next action. These examples deliberately leave room for an unlisted error. The zero-offset shortcut in exercise.py treats a valid zero UTC offset as missing, passes all four selected panels and fails 20 of the 128 rows. Compare wide rows 78 and 80.

Two additional checks run with `python3 collisions.py` and `python3 challenge.py`. The former independently counts panels separating all rule pairs by inclusion-exclusion over 55 equality events. The latter adds only wide row 70 to the original 80 rows, then challenges the selected screens with two new rules. One always holds a known over-threshold approval, ignoring whether it arrived on time. The other treats a zero offset as missing. Wide row 74 catches both. The extended 12-alternative screen needs four rows in the absence of noise, witnessed by 32, 64, 78 and 74. In challenge.csv the two error counts refer to the new rules, while screen_12 keeps the original ten alternatives fixed to compare the three pools fairly.
