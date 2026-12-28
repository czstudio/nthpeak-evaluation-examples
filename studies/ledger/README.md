# How much money can move while every subtotal stays right?

[English](https://www.nthpeak.tech/blog/dataset-delivery#invoice-swap) · [中文](https://www.nthpeak.tech/zh/blog/dataset-delivery#invoice-swap) · [Method notes and sources](reading.md)

Source for invoices.csv and the derived tables is Daqing Chen (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Nth Peak filtered and aggregated the workbook, removed customer and item fields, and generated counterfactual assignments. These data tables retain CC BY 4.0. The new amounts are deliberately constructed examples. No error by the retailer or any agent is alleged.

Use CPython 3.10+ in this folder. To reproduce from the included invoices.csv with the standard library run the following. The commands replace the result tables.

```sh
python3 audit.py
python3 controls.py
python3 density.py
```

For the optional raw replay download [the original ZIP](https://archive.ics.uci.edu/static/public/352/online+retail.zip). First run `python3 raw.py /path/to/original.zip` to check all invoice aggregates with a separate XML reader. To regenerate invoices.csv run `python3 extract.py /path/to/original.zip` with openpyxl 3.1.5 in a scratch copy. Both readers interpret numeric prices through binary64 and shortest decimal text. Neither establishes an exact accounting value beyond the source precision.

We read 541,909 lines. In order, remove 9,288 C-prefixed rows, 1,336 other nonpositive quantities, 1,181 remaining nonpositive prices and four remaining subpenny prices. Keep repetitions. Sum quantity times price in pence for 530,100 rows by workbook date, country of residence and invoice string. All 19,960 IDs are unique at this grain. No FX, timezone conversion or matching of returns to purchases. This is a positive-line export exercise, not net revenue.

- bounds.csv uses 0 through 4 leading keys from date, country, retained line count and invoice. Each group preserves its complete multiset of values. changed and moved_pence are sharp simultaneous maxima. The last two columns are uniform permutation means including fixed points, rounded to three decimals.
- paired.csv identifies a donor invoice for each new amount. Positive delta counts once toward moved pence. groups.csv gives results by date × country × lines. Sort the IDs as text.
- sensitivity.csv recomputes every partition after exclusions. The sort control gives ascending values to ascending invoice strings. Reverse pairs opposite ranks. For equal amounts either assignment may leave some rows correct.
- overlap.csv retains only date × line-count strata with both UK and non-UK observations. Seed −1 is observed. Seeds 0 to 199 shuffle amounts within strata, retaining country sizes. Non-UK totals pool results from separate countries after calculating the within-country maxima. These redraws are scenarios, not population confidence intervals. Use the released row order and CPython random.Random for replay.

中文复算提示。先看 paired.csv 的 invoice、donor 和 delta。按日期、居住国、保留明细条数分组，组内增量之和为零。只加正差额可避免重复计算。数据由 Nth Peak 基于上述公开资料构造，原商户和智能体均未被观测到犯下这些错误。

Try `python3 fixtures.py` to run reconcile.sql against four small controls. The SQL emits both the expected and delivered versions when the multiplicity differs. It returns four discrepancy records for two changed amounts. The last control deliberately repeats complete rows to test bag semantics, outside the one-row-per-invoice contract. For unique invoices enforce the unique key separately.

Run `python3 influence.py` to rebuild placement.csv and influence.csv. The unique largest overlapping amount is £168,469.60 (581483). The exclusion was chosen after looking at the draws. For n values the ordered positions for q025 and q975 are ceil(n/40) and ceil(39n/40). The lower median is used for even n. These are descriptive endpoints, not confidence limits.

For the matched offsetting entry run `python3 paircheck.py /path/to/original.zip`. The check prints transaction fields and equality flags, omitting the customer ID. These rows offset arithmetically. The workbook gives no direct foreign key connecting them. report.sql is for the unique matched IDs only, and fixtures.py also creates report.csv. The full reconciliation remains necessary for missing keys.
