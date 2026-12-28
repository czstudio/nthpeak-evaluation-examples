# Four orders on the original grid, three after adding one price

[Nth Peak article](https://www.nthpeak.tech/blog/spreadsheet-agent-side-effects#grid-audit) · [中文](https://www.nthpeak.tech/zh/blog/spreadsheet-agent-side-effects#grid-audit) · [Design references](sources.md)

This is a constructed test of a grader. No agent produced the variants. No customer workbooks are used. Our acceptance rule permits only the quantity edit, retains the original formula and protects Hold. Independently, the stress test asks how well output values alone reveal arithmetic changes on throwaway copies. Changing a price for this experiment does not authorize a price edit in a returned workbook.

## Audit without an office suite

From this directory, Python 3.10+ with assertions enabled.

    python3 analyze.py | diff -u results.txt -
    python3 check.py | diff -u checks.txt -

[readings.csv](readings.csv) gives 18 variants × 49 settings. Each record identifies the variant, integer quantity, price, target product, numeric total read back after conversion, review flag and formula body without the initial equals sign (or literal 60). One row is one converted workbook. Empty flag means the note was deleted. The two controls, product and reversed, agree numerically. Only product preserves the required expression and flag together. hold_deleted isolates the flag loss. Neither blank flags nor alternative expressions are counted as arithmetic failures. The other 15 variants are defined in [run.py](run.py). Detection requires absolute difference above 0.0000001 in native currency units. This tolerance is for floating-point representation and is not a currency rounding rule.

[analyze.py](analyze.py) enumerates subsets of 48 settings other than (5,12), then the 35 strictly positive settings, and prints coverage histograms, averages and one witness at the minimum size. [check.py](check.py) models the specified branches independently with fractions, checks every observed number and flag, and enumerates the Cartesian product of four disjoint sets of witnesses. Its first witness can differ from the first in analyze.py. The diagnostic example maximizes distinct numeric vectors then distinct binary vectors among the 444 full covers. Binary vectors record only wrong/right per point. Numeric vectors retain ordered totals. Uniform weighting over subsets is hypothetical. The tests and the results used to choose them come from the same finite menu. No out-of-sample performance is estimated.

## Repeat the engine run

Use a disposable copy of this repository, including [the four-sheet fixture](../../agents/workbook-audit.zip). Install LibreOffice and uv. From this directory run the following commands. The engine run replaces readings.csv in that copy only. Quantities are nonnegative integers. The four-order lower bound applies only to the original grid.

    uv run run.py
    python3 analyze.py | diff -u results.txt -
    python3 check.py | diff -u checks.txt -

The recorded run used openpyxl 3.1.5 and LibreOffice 26.8.3.1 (082986e0cae7a351ff1aec9515dba3c453aec5c0). The script rewrites fresh copies of 02-valid.xlsx, supplies the stated expression, uses a temporary LibreOffice profile with default options and converts XLSX to XLSX in seven batches. No manual Calculate Hard command or Microsoft Excel run. The reader opens the converted files once for values and once for expressions. Engines can serialize expressions differently. The expected arithmetic assumes nonnegative inputs, no quantity discounts, no minimum charges and no rounding of the product. Treat the reference expression, input domain and protected fields as contract decisions. Do not run arbitrary submitted workbooks through this fixture generator.

To cite, use Nth Peak, *How to test a spreadsheet agent for unintended edits*, the git revision, and the definition of the input grid. Include the distinction between a diagnostic example and an incidence estimate.

## A post-review falsification test

After inspecting the original grid, a Claude review suggested adding just (11, 13.50). We calculated the 18 new files in a separate conversion batch. The suggestion was selected to break the four-setting bound. It is not a held-out generalization test. [extra.csv](extra.csv) contains only these observations. With both files present check.py also compares all 18 extra totals against its rational model and enumerates subsets of size 1–3 of the expanded 49 nonbaseline points. To regenerate this extension separately, run:

    uv run run.py --extra
    python3 check.py | diff -u checks.txt -
