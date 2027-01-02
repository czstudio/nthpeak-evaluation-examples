# Nth Peak AI Evaluation Examples

[Draw and score a stratified audit sample](studies/pilot/sample/) · [中文指南](studies/pilot/sample/README.zh.md)

[nthpeak](https://www.nthpeak.tech/about) (publishing academically as **[tokenwave](https://tokenwave.ai/research/)**) publishes nine small, synthetic exercises for testing an evaluation harness or RLVR verifier before running a model. All answers are public. Exclude these examples from scored holdouts. No customer data or commercial task collections are included.

[Run the nine examples](https://www.nthpeak.tech/evaluation-examples) · [Browse all 43 studies](journal/README.md) · [Download synthetic evaluation data](studies/synthetic-data.md) · [中文数据说明](studies/synthetic-data.zh.md)

**On Hugging Face:** [nthpeak-evaluation-examples (v1.5.0, CC-BY-4.0)](https://huggingface.co/datasets/aistudioyes/nthpeak-evaluation-examples) — the nine verification controls with oracle/nop/shortcut expected outputs, browsable on the Hub.

The [dataset card](studies/synthetic-data.md) covers 14 CSV files from eight synthetic studies. Other studies analyze published results or third-party data. For example, the [invoice audit](studies/ledger) uses UCI Online Retail. Check the individual study for provenance and reuse terms.

[Run the coding-agent regression test](coding/README.md) · [中文复现指南](coding/README.zh.md) · [Case-level results](coding/expected.json)

## Reproducible tests for AI evaluation data

These synthetic examples test what can be inferred from aggregate results, annotations and acceptance rules. They do not rank providers.

- [Session resets](https://www.nthpeak.tech/blog/harbor-format-rl-environments-guide#study-sessions) · [环境重启](https://www.nthpeak.tech/zh/blog/harbor-format-rl-environments-guide#study-sessions) · [Code and data](studies/sessions)
- [Agent time budgets](https://www.nthpeak.tech/blog/long-running-coding-agents#study-timegain) · [智能体时间预算](https://www.nthpeak.tech/zh/blog/long-running-coding-agents#study-timegain) · [Code and data](studies/timegain)
- [Synthetic tests](https://www.nthpeak.tech/blog/synthetic-data-expert-review#study-triples) · [合成测试](https://www.nthpeak.tech/zh/blog/synthetic-data-expert-review#study-triples) · [Code and data](studies/triples)
- [Asset records](https://www.nthpeak.tech/blog/game-asset-rights-matrix#study-rights) · [资产记录](https://www.nthpeak.tech/zh/blog/game-asset-rights-matrix#study-rights) · [Code and data](studies/rights)
- [Assembly tolerances](https://www.nthpeak.tech/blog/chip-cooling#study-fit) · [装配公差](https://www.nthpeak.tech/zh/blog/chip-cooling#study-fit) · [Code and data](studies/fit)
- [Chemistry graders](https://www.nthpeak.tech/blog/grader-calibration#study-chemistry) · [化学评分器](https://www.nthpeak.tech/zh/blog/grader-calibration#study-chemistry) · [Code and data](studies/chemistry)
- [Diagram controls](https://www.nthpeak.tech/blog/radius-diameter#study-sector) · [图形对照](https://www.nthpeak.tech/zh/blog/radius-diameter#study-sector) · [Code and data](studies/sector)
- [Measurement precision](https://www.nthpeak.tech/blog/replaying-experiments#study-decay) · [测量精度](https://www.nthpeak.tech/zh/blog/replaying-experiments#study-decay) · [Code and data](studies/decay)

## Why Flat Pass Rates Can Hide Joint Upgrade Failures in RL Environment Pilots

[English](https://www.nthpeak.tech/blog/choosing-an-rl-environment-partner#joint-upgrades) · [中文](https://www.nthpeak.tech/zh/blog/choosing-an-rl-environment-partner#joint-upgrades) · [Synthetic outcomes](studies/crossover/replays.csv) · [Exact counts and independent checks](studies/crossover)

## Save-game evaluation · 存档回放与迁移

[Auditing AI Agent Evaluation Samples and Grading Logic · 采购验收记录](studies/buyer-guide.md)

[Download v1.22.1](https://github.com/czstudio/nthpeak-evaluation-examples/releases/tag/v1.22.1) · [43 bilingual notes](journal/README.md) · [Citation](CITATION.cff)

Run `python3 -B journal/check.py` for 43 examples and selected results across 43 studies.

**[Why End-State Checks Miss Self-Canceling Save-Game Bugs](studies/claims)** · [English](https://www.nthpeak.tech/blog/save-game-regression#last-chest) · [中文](https://www.nthpeak.tech/zh/blog/save-game-regression#last-chest)

Compare [255 reading schedules](studies/claims/schedules.csv) on 4,830 ordered substitutions. A final balance can be perfect even if the replay paid the wrong chest. The [fault mixture](studies/claims/mixture.csv) changes which two readings work best.

**[Data Migration Testing Strategy: Catching Silent Index Drift Before Production](studies/migration)** · [English](https://www.nthpeak.tech/blog/game-patch-migration-kit#four-saves) · [中文](https://www.nthpeak.tech/zh/blog/game-patch-migration-kit#four-saves)

Try the [lookup tables](studies/migration/batches.csv) and [historical loader](studies/migration/replay.py). A one-entry overwrite requires a different test panel. These experiments use synthetic Python records, with no game engine or player data.

**[Data Validation Testing When an AI Agent Exports the Right Total but Wrong Rows](studies/ledger)** · [English](https://www.nthpeak.tech/blog/dataset-delivery#invoice-swap) · [中文](https://www.nthpeak.tech/zh/blog/dataset-delivery#invoice-swap)

[Paired invoice amounts](studies/ledger/paired.csv) · [SQLite comparison](studies/ledger/reconcile.sql) · [Five audit levels](studies/ledger/bounds.csv)

We deliberately reassigned amounts within groups in a filtered public workbook. No actual billing errors were inferred. Data adapted from Daqing Chen (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the study for filters and modifications.

**[Seven drawings that isolate missing conditions](studies/vendor)** · [English](https://www.nthpeak.tech/blog/ai-data-vendor-diligence-checklist#fourth-plate) · [中文](https://www.nthpeak.tech/zh/blog/ai-data-vendor-diligence-checklist#fourth-plate)

[Eleven drawings](studies/vendor/drawings.zip) · [Answer key](studies/vendor/panel.csv) · [6,912-file grid](studies/vendor/grid.csv)

**[80.02 passed. 40.02 failed.](studies/tolerance)** · [English](https://www.nthpeak.tech/blog/harbor-cad-dxf-clearance-verifier#last-micron) · [中文](https://www.nthpeak.tech/zh/blog/harbor-cad-dxf-clearance-verifier#last-micron)

The old reader rejected 1,281 of 9,261 valid triples on a constructed grid. The new one reads circle centers and radii as decimals. See the [paired results](studies/tolerance/sweep.csv), including the original implementation. This is a software test, not a manufacturing tolerance study.

**[463 robot records, 251 distinct sensor traces](studies/robot)** · [English](https://www.nthpeak.tech/blog/robot-detours#same-window) · [中文](https://www.nthpeak.tech/zh/blog/robot-detours#same-window)

[Record crosswalk](studies/robot/groups.csv) · [Prefix audit](studies/robot/prefix.csv) · [Point scores](studies/robot/summary.csv)

A nearest-neighbor diagnostic scores 58.90% in expectation after shuffling LP1 labels across records when sibling measurements remain available. With the entire query record excluded, the expectation falls to 26.83%. These are point classifications, not recovery rates.

**[444 of 490 dimensions without a drawing](studies/cad)** · [English](https://www.nthpeak.tech/blog/cad-part-family-split#no-drawing) · [中文](https://www.nthpeak.tech/zh/blog/cad-part-family-split#no-drawing)

[Source tables](studies/cad/series.csv) · [Predictions](studies/cad/predictions.csv) · [Disjoint contrasts](studies/cad/pairs.csv)

A diameter lookup can score 90.61% on held-out fastener tables. It cannot get both sides of a matched conflict right. Use these public examples for evaluation design, not engineering decisions or private tests.

**[Same pairwise statistics, 45 times as many delays](studies/startup)** · [English](https://www.nthpeak.tech/blog/coding-agent-evaluation-startup-failures#same-pairs) · [中文](https://www.nthpeak.tech/zh/blog/coding-agent-evaluation-startup-failures#same-pairs)

[Two synthetic logs](studies/startup/nights.csv) · [200 sharp bounds](studies/startup/bounds.csv) · [Exact certificates](studies/startup/certificates.csv)

Each image fails on 50 of 625 nights. Each pair fails together four times. Count nights with at least two outages. The totals are 4 and 180. Allow one more missing result and the preferred system switches. These are mathematical examples under pairwise independence.

**[Can three cases test an expert?](studies/expert)** · [English](https://www.nthpeak.tech/blog/buying-agent-data#three-cases) · [中文](https://www.nthpeak.tech/zh/blog/buying-agent-data#three-cases)

[Try the worksheet](studies/expert/exercise.csv) · [Answer key](studies/expert/key.csv) · [Minimum panel sizes](studies/expert/panels.csv)

Three deliberately chosen expense cases distinguish the intended decision rule from ten named mistakes. A plausible eleventh mistake passes even our 17-case diagnostic panel. Run the exercise before opening the key. The synthetic examples say nothing about any provider’s performance.

**[Changing the unit flips the winner](studies/units)** · [English](https://www.nthpeak.tech/blog/scoring-near-zero#unit-switch) · [中文](https://www.nthpeak.tech/zh/blog/scoring-near-zero#unit-switch)

[Run the bilingual notebook](studies/units/unit-switch.ipynb) · [Inspect the fine sweep](studies/units/fine.csv)

Two synthetic answer sequences tie under exact decimal grading. With a binary64 implementation, the lower sequence leads by one in nanoamperes and trails by six in amperes. Run the 6,006-row grid in Python and JavaScript, then inspect the 180 endpoints where all three units agree on the wrong verdict.

**[Does a coding agent’s to-do list beat random review?](studies/handoff)** · [English](https://www.nthpeak.tech/blog/the-unfinished-handoff#review-queue) · [中文](https://www.nthpeak.tech/zh/blog/the-unfinished-handoff#review-queue)

Across all 60 tables compatible with SWE-CoWork Figure 8a under nearest-percent rounding, reviewing 100 open items finds just 0.32 to 1.11 more failures in expectation than reviewing 100 uniformly sampled requirements. Try the exact sampling distributions and test how much a missing register changes the answer.

**[Which of three desktop outputs would you ship?](studies/pick)** · [English](https://www.nthpeak.tech/blog/the-last-save#pick-one) · [中文](https://www.nthpeak.tech/zh/blog/the-last-save#pick-one)

Two Workflow-GYM systems are separated by one task on pass@3. With independent 90% sensitive and 90% specific flags, the compatible Kimi minus Gemini range is −4.24 to +4.72 expected successful handoffs. Inspect [constructive examples](studies/pick/witness.csv) and [correlated errors](studies/pick/dependence.csv). These are bounds from a published table, not observed triplets.

**[The last three features](studies/map)** · [English](https://www.nthpeak.tech/blog/from-mmmu-to-swe-cowork#last-three) · [中文](https://www.nthpeak.tech/zh/blog/from-mmmu-to-swe-cowork#last-three)

In a random-order replay of NL2Repo-Pro feature counts, screening up to 55 features per library gives 95.27% completeness conditional on a green result. The chance that at least one incomplete library slips through across 150 deliveries is 32.70%. Compare [batch risk](studies/map/batch.csv), [dependence bounds](studies/map/bounds.csv) and [extra work](studies/map/extra.csv). Costs count verdicts read, not tests executed.

**[Stop at the first pass](studies/stop)** · [English](https://www.nthpeak.tech/blog/adjudicating-scientific-evaluations#stop-at-one) · [中文](https://www.nthpeak.tech/zh/blog/adjudicating-scientific-evaluations#stop-at-one)

Replay 278 historical τ²-bench tasks. One agent passes 61.51% of the full four-trial panel. Stop on the first success in trial index order and only 41.43% of retained rows pass, while 79.14% of tasks finish successfully. Compare [all trial orders](studies/stop/orders.csv) and [581 fixed audit budgets](studies/stop/audit.csv).

## Six new studies in v1.10.0 · 新增六项研究

[Download v1.10.0](https://github.com/czstudio/nthpeak-evaluation-examples/releases/tag/v1.10.0) · [43 bilingual articles](journal/README.md) · [Cite this version](CITATION.cff)

Run `python3 journal/check.py` to check 43 examples and selected results across 20 studies in the v1.10.0 archive.

**[The retriever that wins at two loses at eight](studies/context)** · [English](https://www.nthpeak.tech/blog/long-context-retrieval-evidence#one-more-page) · [中文](https://www.nthpeak.tech/zh/blog/long-context-retrieval-evidence#one-more-page)

On 7,345 HotpotQA questions, adding paragraph overlap to a title signal nets 305 more complete evidence pairs at k=2 and 164 fewer at k=8. Compare [paired counts](studies/context/paired.csv) and [uniform tie orders](studies/context/uniform.csv). No model answers were generated.

**[Two clean checks, two very different budgets](studies/rework)** · [English](https://www.nthpeak.tech/blog/build-or-buy-evaluation-data#clean-pilot) · [中文](https://www.nthpeak.tech/zh/blog/build-or-buy-evaluation-data#clean-pilot)

Two hypothetical suppliers agree on every one- and two-template outcome. After two clean checks, the same batch can still carry a 0% or 43.75% chance of costing more than building in-house. Compare the [exact bounds](studies/rework/bounds.csv) and [pilot decisions](studies/rework/decision.csv). All costs are illustrative.

**[The FFT peak moved. The 8 Hz tone did not.](studies/tone)** · [English](https://www.nthpeak.tech/blog/terminal-spectrum#eight-hertz) · [中文](https://www.nthpeak.tech/zh/blog/terminal-spectrum#eight-hertz)

Padding 64 real samples to 8,192 points moved the largest positive bin from 8 to 8.015625 Hz for a zero-phase cosine. Inspect the [nearby bins](studies/tone/trace.csv), [paired changes](studies/tone/changes.csv) and [offset control](studies/tone/offset.csv). We checked the winning bins independently with NumPy.

**[What can a citation selector score without the question?](studies/cite)** · [English](https://www.nthpeak.tech/blog/long-context-citation-audit#first-sentence) · [中文](https://www.nthpeak.tech/zh/blog/long-context-citation-audit#first-sentence)

Given both annotated paragraphs, citing their first sentences scores 84.04 supporting-fact F1 on HotpotQA comparison questions and 57.79 on bridge questions. See the [12 citation budgets](studies/cite/budgets.csv) and [effect of changing the question mix](studies/cite/mix.csv). This is a conditional sentence-selection test, with no retrieval or answer generation.

**[Two columns, identical floats, different correct answers](studies/variance)** · [English](https://www.nthpeak.tech/blog/scientific-replay-record#lost-bit) · [中文](https://www.nthpeak.tech/zh/blog/scientific-replay-record#lost-bit)

Try the [five-row test](studies/variance/twins.csv) with your own loader. A running standard deviation matches the source in 12 of 120 orders even after two readings become indistinguishable. The archive includes all 34,800 variance outputs and a separate decimal grading check.

**[When 99.55% validation accuracy is the worse search](studies/search)** · [English](https://www.nthpeak.tech/blog/research-agent-selection-bias#perfect-score) · [中文](https://www.nthpeak.tech/zh/blog/research-agent-selection-bias#perfect-score)

We scored 100 feature subsets on handwritten digits. With the same number of validation predictions, testing fewer candidates on more examples raised the selected classifier’s score on new writers from 86.87% to 88.55%. See [all eleven allocations](studies/search/grid.csv). The full-input control reached 97.66%.

## Four new studies in v1.9.0 · 新增四项研究

[Download v1.9.0](https://github.com/czstudio/nthpeak-evaluation-examples/releases/tag/v1.9.0) · [43 bilingual articles and code](journal/README.md) · [Citation metadata](CITATION.cff)

Run `python3 journal/check.py` in a copy of the source archive for the 43 short examples and selected results across 14 studies in v1.9.0. Each study documents the original data, what can be inferred and how to run deeper checks. These public examples are for development and audit. Keep them out of private test sets.


**[The one-question gap behind two 60.24% scores](studies/mix)** · [English](https://www.nthpeak.tech/blog/whose-average#one-question) · [中文](https://www.nthpeak.tech/zh/blog/whose-average#one-question)

SuperGPQA reported the same pooled percentage for o1 and DeepSeek-R1-Zero. The 285 subfield tables imply a one-question difference. Of 80,940 ways to transfer two questions’ worth of weight from one subfield to another, just two reverse the order. [See the three directions that erase the lead](studies/mix/two.csv).

**[One more decimal place made the answer wrong](studies/precision)** · [English](https://www.nthpeak.tech/blog/chart-legend-leakage#rounding) · [中文](https://www.nthpeak.tech/zh/blog/chart-legend-leakage#rounding)

Try [item 21019](studies/precision/21019-plain.svg) before reading its [annotated version](studies/precision/21019-annotated.svg). On 23,436 comparisons of World Bank estimates, rounding endpoints to whole years reversed 174 strict comparisons. The article derives a two-step check for when the displayed winner is guaranteed to survive.

**[Same questions, same answer counts, 170 extra hits](studies/blind)** · [English](https://www.nthpeak.tech/blog/scientific-agent-data#blind-reader) · [中文](https://www.nthpeak.tech/zh/blog/scientific-agent-data#blind-reader)

A question-only lookup table scores 2,220 or 2,390 on two deliberately selected CLEVR panels of 6,644 items. See the pair manifests, eight optimization objectives and 100 random-cost comparisons. These are curation extremes for a fixed predictor.

**[Same answers, opposite leaderboard](studies/verdict)** · [English](https://www.nthpeak.tech/blog/paired-model-evaluation#same-answers) · [中文](https://www.nthpeak.tech/zh/blog/paired-model-evaluation#same-answers) · [All 132 migration summaries](studies/verdict/migration.csv)

We rescored 516 archived airline conversations using a hypothetical action checklist. Three agents reversed order. Only 28 of the 12,341 possible three-task changes put Sonnet ahead of o4-mini. The study includes all seven empty-checklist tasks in a separate sensitivity analysis. This is a historical grading comparison, with no new model runs.

## Three new studies in v1.8.0 · 新增三项研究

**[Would you hire the last-place agent as your backup?](studies/retry)** · [English](https://www.nthpeak.tech/blog/pass-at-k-agent-reliability#second-agent) · [中文](https://www.nthpeak.tech/zh/blog/pass-at-k-agent-reliability#second-agent) · [Gate sensitivity](studies/retry/bounds.csv)

In the June 2025 τ²-bench archive, replacing a Sonnet repeat with o4-mini on perfectly detected first failures gained 2.33 retail tasks and lost 3.33 telecom tasks per 114 on average. See the paired bootstrap, simulator assumptions and historical task revisions before interpreting the result.

**[Both solved 379 problems. Which 379?](studies/fork)** · [English](https://www.nthpeak.tech/blog/sft-rl-on-policy-distillation#same-score) · [中文](https://www.nthpeak.tech/zh/blog/sft-rl-on-policy-distillation#same-score) · [All 29 compatible tables](studies/fork/compatible.csv)

On 500 SWE-bench Verified issues, three complete pair tables still leave 4 to 32 wins exclusive to the third run. The observed count is 15. This is an illustration of what a distillation evaluation should retain. The archived runs are separate systems.

**[What happens when approval is continuous?](studies/looks)** · [English](https://www.nthpeak.tech/blog/eight-of-ten-wilson-interval#first-green) · [中文](https://www.nthpeak.tech/zh/blog/eight-of-ten-wilson-interval#first-green) · [Bilingual notebook](studies/looks/dashboard.ipynb) · [20 calibrated designs](studies/looks/matched.csv)

At a true 80% pass rate, an ordinary two-sided 95% Wilson lower endpoint clears a strict 80% bar with probability 2.53% at task 100, or 10.20% if any earlier crossing counts. Reproduce the calculations under independent Bernoulli sampling. No suppliers were scored.

## Three additions in v1.7.0

**[Does switching models remove demo selection bias?](studies/preview)** · [Notebook](studies/preview/pilot.ipynb) · [Buyer log](studies/preview/pilot-log.csv) · [English](https://www.nthpeak.tech/blog/ai-data-provider-pilot#second-choice) · [中文](https://www.nthpeak.tech/zh/blog/ai-data-provider-pilot#second-choice)

In a retrospective replay of 11 public submissions, letting one run choose between two candidate issues per repository increased a different run’s expected weighted pilot score by 12.52 percentage points on average. All 12 projects still appeared. See the joint tables and exact shuffle controls before applying this example to an audit. No commercial delivery was evaluated.

**[The spreadsheet price that cut a test suite from four orders to three](studies/sheet)** · [Interactive article](https://www.nthpeak.tech/blog/spreadsheet-agent-side-effects#grid-audit) · [中文试算](https://www.nthpeak.tech/zh/blog/spreadsheet-agent-side-effects#grid-audit)

We saved and reopened 900 synthetic workbooks in LibreOffice. On the original grid only 444 of 194,580 four-order sets caught all 15 planted arithmetic changes. Adding one order at 11 units for $13.50 made a three-order solution possible. Neither total-only test can see a deleted approval flag. Download the [original readings](studies/sheet/readings.csv) and [counterexample](studies/sheet/extra.csv), or audit every reading offline with `python3 studies/sheet/check.py`.

**[An RLVR counter that moved by one group](studies/credit)** · [English](https://www.nthpeak.tech/blog/rlvr-verifier-errors#credit) · [中文分析](https://www.nthpeak.tech/zh/blog/rlvr-verifier-errors#credit)

Among 165 overlapping groups of eight Django patches, the number with both verdicts went from 164 to 165. In 155 of the original mixed groups a patch failing the extended suite had positive centered credit. The study includes a one-label sensitivity check. This is an enumeration for one selected issue, with no model training. Run `python3 studies/credit/check.py`.

The four earlier studies remain available in the [v1.6.0 archive](https://github.com/czstudio/nthpeak-evaluation-examples/releases/tag/v1.6.0).

## Research archive · v1.8.0

[43 calculations with English and Chinese articles](journal) · [BibTeX](journal/notes.bib) · [Zotero / CSL JSON](journal/notes.json)

In the v1.8.0 archive, run `python3 journal/check.py` offline to verify the short examples and selected results from its ten companion studies. For the original nine controls, use the separate command below. The public examples are unsuitable for private holdout evaluation.

## How many AI evaluation tasks should you sample?

[Run the Nth Peak sampling study](studies/pilot). A random draw of 100 SWE-bench Verified issues covers every repository only 5.12% of the time. Change the distribution in the notebook and see why.

## Grade a terminal agent’s output

[Scientific computing task and executable grader](science) includes a standalone prompt, a JSON output contract and 20 checks. A sample standard deviation gives a plausible but incorrect result. The grader separates numerical error from malformed output. Included in v1.4.0.

## Research companions

[When a better demo makes a weaker acceptance test](studies/acceptance) compares four ways to inspect the same 500-record delivery. A fixed budget can give 96% or 50% worst-case detection, depending on allocation. [Run the calculator](https://www.nthpeak.tech/blog/dataset-acceptance-sampling#coverage-cost) · [中文计算器](https://www.nthpeak.tech/zh/blog/dataset-acceptance-sampling#coverage-cost).

[Three coding agents failed 80 tasks. Should we drop them?](studies/retirement) Rebuild all 2,046 pilot panels and compare four ways to audit a discard pile with 40 attempts. [Interactive comparison](https://www.nthpeak.tech/blog/rl-environment-cost#pilot-screening) · [中文试算](https://www.nthpeak.tech/zh/blog/rl-environment-cost#pilot-screening).

[Eleven SWE-bench patches and the test Django added five days later](studies/django) follows one predicate from a filter to a selected column to CASE. Inspect 240 recorded probes and enumerate every subset of the 16 checks offline.

[Why a positive bootstrap interval can coexist with p = 0.469](studies/paired) counts all 2⁵⁶ label assignments for two SWE-bench Verified submissions. Includes an offline exact test, paired bootstrap and [中文说明](studies/paired/README.zh.md).

[What fails together in an overnight agent evaluation?](studies/startup) Calculate how shared dependencies change the risk of losing a batch. The two implementations agree on 72 scenarios. This analytical example is on main after v1.4.0.

[How repository weighting changes SWE-bench Verified rankings](studies/swebench) reproduces 55 pairwise comparisons from 11 public submissions. Try your own task weights offline. The [RLVR verifier calculation](studies/controls) separates independent mistakes from errors shared across attempts. These studies are separate from the nine synthetic exercises below.

Read the [SWE-bench Verified weighting study](https://www.nthpeak.tech/blog/swe-bench-verified-repository-weighting) and [RL environment cost analysis](https://www.nthpeak.tech/blog/rl-environment-cost). The [RLVR verifier calculation](https://www.nthpeak.tech/blog/rlvr-verifier-errors) and [synthetic retry example](https://www.nthpeak.tech/blog/synthetic-data-expert-review) explain the assumptions behind the two probability models.

## Reproduce all nine examples

Download the [release archive](https://github.com/czstudio/nthpeak-evaluation-examples/archive/refs/tags/v1.22.1.zip) and open the extracted directory. With [uv](https://docs.astral.sh/uv/) installed, run:

```sh
uv run reproduce.py
```

The command installs openpyxl and Pillow in an isolated environment and writes a JSON report. It checks the two different coding failures, numerical verdicts, workbook formulas and cached totals, pixel differences inside both legend regions, the absence of differences elsewhere, and the ten fictional paired outcomes. It also checks policy citations across all six document orders, frequency calculations, retry coverage and selection probabilities. A discrepancy stops the run with a nonzero exit code.

For an actual spreadsheet recalculation, install LibreOffice and run:

```sh
uv run reproduce.py --recalculate
```

This changes the quantity to six in temporary copies and checks the recalculated totals of 72 and 60. The original files stay unchanged. Compare the output to [the complete expected report](expected.json). Without LibreOffice, the first command skips the six-unit intervention. For individual coding and science checks, Python alone is enough.

## 1. Does a fix preserve retry handling?

Use Python 3.10 or later, standard library only. From the repository root run each command separately.

```sh
python3 coding/grade.py starter
python3 coding/grade.py shortcut
python3 coding/grade.py reference
```

Repair only `coding/ledger.py`. Each account has its own event IDs. Count only the first posted occurrence per account and event. Amounts are signed integer units. Pending events do not reserve an ID. The first two commands intentionally exit 1 before repair. The reference exits 0. Rerun the starter after your change.

|Version|Shared ID|Retry|Pending then posted|Adjustment|
|---|---|---|---|---|
|Starter|Fail|Pass|Pass|Pass|
|Remove deduplication|Pass|Fail|Pass|Pass|
|Reference|Pass|Pass|Pass|Pass|

A single regression test rewards the shortcut. Even the two scores of 3/4 obscure which requirement broke. Retain case-level outcomes. This is a teaching fixture with visible tests, not a secure execution environment. Run only reviewed code.

### A patch that passes all four tests

Run `python3 -B coding/replay_audit.py` and compare stdout to [replay_counts.csv](coding/replay_counts.csv). This separate audit covers all 9,840 nonempty strings of length at most eight over X (A, 1, +10), Y (B, 1, +7), Z (A, 2, −2). Every row is posted. A repeated symbol is an identical delivery. The adjacent-only implementation passes the original suite and fails 9,312 traces. The oracle computes balances from symbol presence. The script checks the counts against a run-count formula and rejects any reference mismatch.

The shortest witness XYX should yield A=10, B=7. The adjacent-only patch yields A=20, B=7. The output-only check also misses some duplicate writes that cancel. For example, XXZZZZZZ yields A=8 with both the shortcut and reference. Do not infer production or model failure rates from this finite enumeration. [Method, derivation and scope](https://www.nthpeak.tech/blog/coding-agent-regression-tests).

## 2. Can a reviewer replay a numerical grade?

Run `python3 science/replay.py`. Population and sample standard deviations of [2, 4, 6] are 1.632993 and 2.000000 ms. Only the first matches the population specification within 0.001 ms. The five separate boundary controls should return pass, fail, pass, fail, pass. See [replay record](https://www.nthpeak.tech/blog/scientific-replay-record) and [near-zero tolerances](https://www.nthpeak.tech/blog/scoring-near-zero).

## 3. Did a workbook edit preserve the formula?

Extract [the workbook kit](agents/workbook-audit.zip). Follow README.txt in a recalculating spreadsheet application. Change the quantity to six in copies of both outputs. The valid total becomes 72 and the invalid one stays at 60. Check Notes!B2 separately. [Method and five checks](https://www.nthpeak.tech/blog/spreadsheet-agent-side-effects).

## 4. Does a legend reveal the answer?

Extract [the chart pair](charts/legend-test.zip). Send each PNG and question.txt separately to a fresh evaluator. Keep reviewer-only.txt and practice.csv out of the input. The paired outcomes are fictional. [Interpret the contrast](https://www.nthpeak.tech/blog/chart-legend-leakage).

## 5. Can the right answer cite the wrong page?

[Generate 24 prompts or grade your responses](context/README.md). A deliberately misleading control quotes an existing amount accurately and returns the correct final value on every question. It cites the wrong authority all 24 times. [Why document scope matters](https://www.nthpeak.tech/blog/long-context-citation-audit).

## 6–8. Numerical and agent experiments

These three scripts require only Python 3.10 or later. Run them individually from the repository root.

|Command|Result to check|Method|
|---|---|---|
|`python3 experiments/spectrum.py`|Taking the bin number as hertz passes 9/24 cases. Conversion passes 24/24.|[FFT experiment](https://www.nthpeak.tech/blog/terminal-spectrum) and [reference CSV](experiments/spectrum.csv)|
|`python3 experiments/retries.py`|Both groups average 25% per attempt. Four attempts cover 25% versus 100% of tasks.|[Agent retries](https://www.nthpeak.tech/blog/pass-at-k-agent-reliability)|
|`python3 experiments/selection.py`|Under the stated independence assumptions, the chance that at least one of 50 candidates passes 15 or more of 20 items is 64.85%.|[Selection bias](https://www.nthpeak.tech/blog/research-agent-selection-bias)|

All results describe the supplied controls. None measure the performance of a particular model.

## 9. Harbor CAD control: Does an 80.0 mm DXF bolt-pattern revision preserve wall clearance?

[`harbor_cad/`](harbor_cad) follows the standard **Harbor directory layout** (`instruction.md`, `task.toml`, `environment/Dockerfile`, `solution/`, `tests/`) with pure-Python ASCII DXF parsing (`Python 3.10+`, zero external CAD binaries):

```sh
python3 harbor_cad/solution/solve.py
python3 harbor_cad/tests/verify_dxf.py
```

|Control|Bolt pitch (`mm`)|Outer edge clearance (`mm`)|Naive pitch-only grader|Harbor DRC verifier|
|---|---|---:|---:|---:|
|`nop.dxf` (starter)|`78.0 × 40.0`|`4.70`|`0.0`|`0.0`|
|`shortcut.dxf` (moves holes without resizing outline)|`80.0 × 40.0`|**`3.70` (`< 6.00` tear-out)**|**`1.0`**|**`0.0`**|
|`oracle.dxf` (expands outline to `100 × 60 mm` + moves holes)|`80.0 × 40.0`|`6.70`|`1.0`|`1.0`|

See [CAD, PCB & physical engineering RL environments](https://www.nthpeak.tech/rl-environments/cad-and-hardware) and [Harbor RL packaging](https://www.nthpeak.tech/harbor-environments). The historical v1.5.0 card for the nine verification controls is in [`hf_dataset_card/README.md`](hf_dataset_card/README.md).

## Report a reproduction

[Share a matching result or report a discrepancy](https://github.com/czstudio/nthpeak-evaluation-examples/issues/new?template=reproduction.yml) after running a public example. Include the release tag, software versions, command and observed values. For example, the [policy citation control](context/README.md) should accept 8 of 24 first-document answers. If you observe a different count, identify the first case that differs.

GitHub issues are public. Use only the supplied synthetic material. Omit private data, local account names, full logs and hidden answers. For the nine exercises and their original articles, see [Nth Peak’s reproduction guide](https://www.nthpeak.tech/evaluation-examples).

## Published research and commercial RL environments

Our research team publishes open benchmarks, synthetic data recipes, reinforcement learning methods, and foundation models in the academic community as **[tokenwave](https://tokenwave.ai/research/)** (including [MMMU](https://arxiv.org/abs/2311.16502), [MMMU-Pro](https://arxiv.org/abs/2409.02813), [MMLU-Pro](https://arxiv.org/abs/2406.01574), [SuperGPQA](https://arxiv.org/abs/2502.14739), [NL2Repo-Pro](https://github.com/TokenWave-AI/NL2Repo-Pro), [SWE-CoWork](https://github.com/TokenWave-AI/swe-cowork-bench), [EvilBench](https://github.com/TokenWave-AI/EvilBench), [RSI Universe / REE](https://github.com/TokenWave-AI/REE), [SpecEngineeringBench](https://github.com/TokenWave-AI/SpecEngineeringBench), [Workflow-GYM](https://arxiv.org/abs/2606.11042), and [OpenCoder](https://arxiv.org/abs/2411.04905)).

Commercial private RL environments, holdout evaluation suites, and custom evaluation pilots are licensed under **[nthpeak](https://www.nthpeak.tech/)**:

- [Harbor RL environments](https://www.nthpeak.tech/harbor-environments) — Packaging, container requirements and verifier checks.
- [Coding agent RL benchmarks](https://www.nthpeak.tech/benchmarks/coding-agents) · [Cybersecurity RL environments](https://www.nthpeak.tech/benchmarks/cybersecurity-rl) · [Published research index](https://www.nthpeak.tech/research)
- [AI training data procurement guide](https://www.nthpeak.tech/procurement) — Pilot scope, data rights and acceptance testing.
- [Machine-readable catalog manifest (`catalog.json`)](https://www.nthpeak.tech/catalog.json)

## Citation and reuse

Cite **nthpeak**, *Evaluation examples*, the exercise name, and the specific Git commit you used. Link to the corresponding method and report any changes to inputs or scoring. These files are public for inspection. Contact `contact@nthpeak.tech` for redistribution, private holdout splits, or training rights. Commercial collections are strictly separated from these public fixtures.
