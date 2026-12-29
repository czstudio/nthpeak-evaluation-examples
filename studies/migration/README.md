# Data Migration Testing Strategy: Catching Silent Index Drift Before Production

[English](https://www.nthpeak.tech/blog/game-patch-migration-kit#four-saves) · [中文](https://www.nthpeak.tech/zh/blog/game-patch-migration-kit#four-saves) · [Sources](reading.md)

Run in this directory with CPython 3.10+ and assertions enabled. The scripts replace the generated CSVs. control.py, patched.py, legacy.json, native.json, versions.csv and replay.py are unchanged files from Nth Peak’s [two-slot migration exercise](https://www.nthpeak.tech/patch-replay.zip). Both loaders are teaching examples for valid fixtures. Neither is a general save validator.

```sh
python3 replay.py
python3 sweep.py
python3 verify.py
python3 sampling.py
python3 batches.py
python3 twice.py
python3 independent.py
```

The original example actually inserts a new destination. The expanded stress test holds the set of eight destination IDs fixed. It models alternative historical lookup tables, not eight-slot executions of the two-slot patch. All items are synthetic. Indexes start at 0.

- loaders.csv compares the semantic checkpoint at both conversions. The replay command separately uses fresh processes. The control misreads slot 1 but remains stable after one conversion.
- supports.csv groups incorrect tables by the set of slots where their responses differ. panels.csv evaluates 256 panels per family. A probe supplies a distinct legacy slot and a trusted expected checkpoint. The slots field is a string of digits, so keep leading zeros. The mask column is an integer with slot 0 as the least significant bit. minimum.csv counts best panels, with first in lexicographic order.
- A one_move removes one item and inserts it at another position. There are 49 unique incorrect tables after deduplicating adjacent swaps. neighbors is its seven adjacent swaps. bijection covers all incorrect permutations. one_wrong changes exactly one slot to another existing destination, duplicating a value. These families overlap. Do not sum their sizes.
- sampling.csv gives the probability of detecting every incorrect table in one specified family under independent draws with replacement. This is coverage of a family, not the probability of seeing a production defect. The relative weights for the three scenarios are [1,1,1,1,1,1,1,1], [16,8,4,2,1,1,1,1] and [1,1,1,1,1,1,0,0]. The integer recursion is exact, the table rounds to ten places. An independent counting formula checks the first 40 uniform draws.

中文。两槽位实测与八槽位枚举是两个实验。旧存档的预期目的地必须来自独立的历史记录。如果从待验收的新表反推答案，就失去了参照。

batches.py runs an additional synthetic eight-slot loader in eight subprocesses. Each process receives one panel across 49 move tables, nine insertion positions including a harmless append, a nonadjacent exchange and a clean table. For each selected slot, runner.py converts the old object and reads the resulting object a second time after JSON serialization. batches.csv contains the expected and observed IDs. The loader is deliberately minimal. Only valid test records are supplied.

twice.csv reports coverage after one or two single-item moves, excluding the correct table. independent.py inverts subset counts and checks all 441 rows of sampling.csv. The original replay.py supports Python 3.9, while the full study requires 3.10 or newer.

[Open the bilingual notebook](https://github.com/czstudio/nthpeak-evaluation-examples/blob/v1.20.0/studies/claims/save-replay.ipynb) to reproduce both examples with five standard-library cells, offline or in Jupyter.
