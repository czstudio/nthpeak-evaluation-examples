# Evaluation Grader Review Worksheet / 评测评分器审查工作表

**Nth Peak Public Research Release** · [nthpeak.tech](https://www.nthpeak.tech)

Two synthetic save-game studies that suggest questions to ask when reviewing an evaluation grader. They do not test AI agents or supplier datasets.

两项合成存档研究，为审查评测评分器提供可参考的核查问题。它们不测试 AI 智能体，也不测试供应商数据集。

---

## Why Flawed Grading Logic Can Pass Superficial Acceptance Checks / 为什么有缺陷的评分逻辑能通过表面验收

Two grading shortcuts create false confidence:

1. **Outcome-only grading**: checking only the terminal state can miss intermediate corruption when divergent paths converge.
2. **Self-consistency grading**: repeated-read stability (`first == second`) or native-schema passes do not prove semantic accuracy; without an independent reference, errors can stay consistent across repeated reads without being detected.

两类评分捷径容易制造虚假信心：

1. **仅看终态评分**：当不同路径收敛到同一终值时，只查终态可能漏掉过程错误。
2. **仅看自洽性评分**：两次读取保持一致（`first == second`）或通过新格式检查并不代表语义正确；缺少独立参照时，错误可能在两次读取中保持一致而不被发现。

The two synthetic studies below illustrate two analogous failure modes. Applying them to a supplier's grader requires tests built on that grader.

以下两项合成研究展示两类相似的失效模式；若要应用于供应商评分器，必须基于该评分器本身构建测试。

---

## Example 1: Intermediate Checkpoints vs. Final State (`claims/`) / 案例一：过程检查点与终态对比（`claims/`）

[English](https://www.nthpeak.tech/blog/save-game-regression#last-chest) · [中文](https://www.nthpeak.tech/zh/blog/save-game-regression#last-chest) · [Sources](claims/reading.md)

Run in `claims/` with CPython 3.10+ and assertions enabled (follow the [README](claims/README.md) in order, including `python3 schedule.py` to generate `frontier.csv`). This synthetic Python harness involves no game engine, player telemetry, or trained agent, and never modifies real save files.

在 `claims/` 目录中用 CPython 3.10+（开启断言）运行（按 [README](claims/README.md) 顺序执行，其中 `python3 schedule.py` 会生成 `frontier.csv`）。该合成 Python 测试框架不涉及游戏引擎、玩家遥测或已训练智能体，也不会改动任何真实存档。

- **Setup & core trap / 设定与核心陷阱**: Starting wallet is `28`; 8 chests (`A–H`) each pay `7` once. Across all `4,830` equally weighted wrong 4-claim pairs, the final wallet is `56` (`traces.csv` logs anomalous balance minus correct balance). In this setup, the final balance (step `8`) misses every **equal-count** substitution (`0/4,830`). It can still matter for count-changing errors: in `mixture.csv` at deletion fraction `p=1`, any optimal two-read pair ends at step `8` (confirm the two uniformly weighted mixed error families in `mix.py`).
  初始钱包为 `28`，8 个宝箱（`A–H`）各支付一次 `7`。全部 `4,830` 组等权错误四选组合的终态余额均为 `56`（`traces.csv` 记录异常余额减正确余额）。在此设定下，终态余额（第 `8` 步）会漏掉所有**等数量**替换（`0/4,830`），但对改变数量的错误仍可能有效：在 `mixture.csv` 中删除比例 `p=1` 时，任意最优两读组合都以第 `8` 步结尾（混合的两个等权错误族请在 `mix.py` 中核对）。
- **Frontier Tables, order & stress / 前沿表、顺序与压力检验**: `schedules.csv` (`signatures` = distinct observation signatures; `one`–`four` = detections by substitution distance) and `frontier.csv` compare intermediate schedules (e.g., `2-5`; `1-2-3-4-5-6-7`). `readout.csv` and `restart.csv` (16 fresh launches) check visit order and process isolation. `stress.csv` varies reward weights—with unequal rewards, this isolates future payments and may not correspond to earnings from past visits. `regret.csv` reports `worst_gap` across `16` scenarios, while an **independent set simulation** enumerates all `255` choices and checks `end`, `at_2_5`, and `best`.
  `schedules.csv`（`signatures` 为不同观测签名数，`one`–`four` 为按替换距离统计的检出数）与 `frontier.csv` 用于对比过程读数方案（如 `2-5`、`1-2-3-4-5-6-7`）。`readout.csv` 与 `restart.csv`（16 次独立进程启动）检验访问顺序与进程隔离。`stress.csv` 改变奖励权重——在不等额奖励下，这仅隔离未来收益，未必对应历史访问收入。`regret.csv` 报告 `16` 个场景下的 `worst_gap`，而**独立集合模拟**枚举全部 `255` 种选择并核验 `end`、`at_2_5` 与 `best`。
- **Limits / 适用边界**: Conditional on equally weighted, equal-count substitutions, equal rewards, and a fixed route (two-read recommendations such as `2-5` apply only under these conditions). `worst_gap` is an exact scenario case fraction—never an estimate of **player risk**, and neither study estimates production risk.
  结论仅适用于等权、等数量替换、等额奖励与固定路线（如 `2-5` 等两读推荐仅在此条件下成立）。`worst_gap` 是各场景样本数的精确比例，绝非**玩家风险**估计，两项研究亦不估计生产风险。

---

## Example 2: Independent Ground Truth vs. Round-Trip Stability (`migration/`) / 案例二：独立真值与回环稳定性对比（`migration/`）

[English](https://www.nthpeak.tech/blog/game-patch-migration-kit#four-saves) · [中文](https://www.nthpeak.tech/zh/blog/game-patch-migration-kit#four-saves) · [Sources](migration/reading.md)

Run in `migration/` with CPython 3.10+ and assertions enabled (follow the [README](migration/README.md) in order, including `python3 verify.py` to generate `loaders.csv`). `control.py`, `patched.py`, `legacy.json`, `native.json`, `versions.csv`, and `replay.py` are unchanged from Nth Peak's [two-slot migration exercise](https://www.nthpeak.tech/patch-replay.zip). The suite uses synthetic items and teaching loaders, not general validators.

在 `migration/` 目录中用 CPython 3.10+（开启断言）运行（按 [README](migration/README.md) 顺序执行，其中 `python3 verify.py` 会生成 `loaders.csv`）。`control.py`、`patched.py`、`legacy.json`、`native.json`、`versions.csv` 与 `replay.py` 均未改动，直接取自 Nth Peak 的[两槽位迁移练习](https://www.nthpeak.tech/patch-replay.zip)。该套件使用合成条目与教学加载器，而非通用校验器。

- **Main result / 核心结论**: The two-slot live test inserts a new destination; the eight-slot enumeration fixes 8 destination IDs to model candidate historical lookup tables. Four suitably chosen probes can detect all `49` one-move table errors: each move changes a contiguous block of at least two slots, so probes must hit every adjacent pair. Slots `1,3,5,6` do this; three probes cannot.
  两槽位实测插入了新目的地，八槽位枚举则固定 8 个目的地 ID 以建模候选历史映射表。四个恰当选取的探针可检出全部 `49` 个单次移动错误表：每次移动都会改变至少两个连续槽位，因此探针必须覆盖每一对相邻槽位；槽位 `1,3,5,6` 能做到，三个探针则不能。
- **Reference, families & weights / 独立参照、错误族与权重**: `loaders.csv` shows a loader can pass native-schema checks and stay stable on re-reads (`first == second`) while failing independent historical expectations. `neighbors` ⊂ `one_move` ⊂ `bijection` overlap (never sum them); `one_wrong` creates a duplicate and is **disjoint** from all three. `sampling.csv` checks sensitivity to probe-sampling weights, where coverage means detecting *every* incorrect table in the specified family (not production defect rate). `batches.csv` performs a subprocess and second-read check, not an order-sensitivity check.
  `loaders.csv` 表明加载器即便通过新格式检查且两次读取一致（`first == second`），仍可能违背独立历史预期。`neighbors` ⊂ `one_move` ⊂ `bijection` 彼此重叠（切勿相加）；`one_wrong` 会产生重复项，与前三者**互斥**。`sampling.csv` 检验对探针采样权重的敏感性，其中覆盖率指检出指定错误族中的**每一个**错误表（而非生产缺陷率）。`batches.csv` 仅检验子进程执行与二次读取，不检验顺序敏感性。

---

## Blank Supplier Evidence Table / 空白供应商核查记录表

- **Supplier & Grader ID / 供应商与评分器编号**:
- **Reviewer & Date / 审查人与日期**:
- **Reproduction Command / 复现命令**:

| Check / 核查项 | Worked Example / 参考案例 | Pass Criteria / 通过标准 | Supplier Evidence Inspected / 供应商核查证据 | Result / 结论 |
|---|---|---|---|---|
| **Intermediate vs. Final State / 过程与终态** | `claims/`: `frontier.csv`, `schedules.csv` | An injected wrong intermediate state with a correct final state is rejected, when the task specification makes that state an error. / 当任务规范将某过程状态定义为错误时，终态正确但注入错误过程状态的用例被拒绝。 | | `[ ] Pass` `[ ] Fail` `[ ] N/A` |
| **Order & Process Isolation / 顺序与进程隔离** | `claims/`: `restart.csv`, `readout.csv`; `migration/`: `batches.csv` (subprocess & second-read) | Fresh processes, second reads, and varied step orders yield expected verdicts where order or isolation matters. / 在顺序或隔离性相关的场景下，独立进程、二次读取及变换步骤顺序均产生预期判定。 | | `[ ] Pass` `[ ] Fail` `[ ] N/A` |
| **Independent Ground Truth / 独立真值参照** | `migration/`: `loaders.csv`, `minimum.csv` | Expected labels come from an independent reference, not candidate self-consistency (`first == second`). / 预期标签来自独立参照，而非候选系统自身的一致性（`first == second`）。 | | `[ ] Pass` `[ ] Fail` `[ ] N/A` |
| **Error Families & Weights / 错误族与权重敏感性** | `claims/`: `stress.csv`, `regret.csv`; `migration/`: `sampling.csv` | Overlapping vs. disjoint error classes, probe-sampling weights, and worst-case gaps are documented and tested. / 重叠与互斥错误类、探针采样权重及最坏差距均有说明与测试。 | | `[ ] Pass` `[ ] Fail` `[ ] N/A` |
| **Scope & Non-Claims / 边界与非结论声明** | `claims/` & `migration/` limits | Synthetic coverage is not framed as player or production risk, and fixture validity limits are stated. / 合成覆盖率不被表述为玩家或生产风险，并明确夹具适用限制。 | | `[ ] Pass` `[ ] Fail` `[ ] N/A` |

- **Decision / 结论**: `[ ] Accept / 通过`  `[ ] Hold / 暂缓`  `[ ] Reject / 退回`
- **Follow-Ups / 待跟进事项**:
