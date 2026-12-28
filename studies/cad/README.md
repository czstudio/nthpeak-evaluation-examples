# Can a CAD dimension test be passed without a drawing?

[English](https://www.nthpeak.tech/blog/cad-part-family-split#no-drawing) · [中文](https://www.nthpeak.tech/zh/blog/cad-part-family-split#no-drawing) · [Evidence notes](reading.md)

Given only the nominal thread diameter, predict the recorded width across flats from other tables. Leave out one table at a time. The rule matches 444 of 490 entries, counting five abstentions as misses. This is a public catalog reconstruction exercise. No visual model was run. Do not use these data for engineering acceptance or as a secret test.

## Offline replay

Run from this folder with Python 3.10+ and SQLite 3.25+ with assertions enabled. No additional packages are needed. These commands overwrite the corresponding derived CSV files.

```sh
python3 audit.py
python3 contrast.py
python3 checks.py
python3 robustness.py
python3 generators.py
```

The ID is the one-based data row in dimensions.csv, excluding its header. Units are millimetres. Use series.csv to locate source tables and the line column for one-based source lines. The four field names are kept separate. A blank prediction is an abstention. Compare decimal numbers exactly. Smaller widths break ties.

- predictions.csv records held-out predictions and support. The series_width_vote control gives one vote per distinct (series,width) at a given diameter.
- pairs.csv contains two separate maximum disjoint panels. A row may recur across panels. Both series in a pair are held out together. hits counts correct individual entries, zero or one. Both-correct is zero by construction. The pairing chooses the two largest answer bins, breaking ties by ascending width, then takes the last remaining source row from each bin.
- sensitivity.csv includes every eligible unordered pair. Rows recur. These are not independent observations. checks.py recalculates votes using SQL and integer hundredths of a millimetre.
- robustness.csv refits on each named subset. Omitting the three worst series is post hoc. The four single-field subsets use only the matching training field.
- blocked.csv uses generator-level exclusions. ISO4036 has no direct matching dispatch entry, so both comparison fits exclude it. Generator names are implementation groups, not guaranteed design families.

## Rebuild the inputs

Download the [pinned upstream archive](https://codeload.github.com/shaise/FreeCAD_FastenersWB/zip/7e48c4e33ca441f99793f22a074e32de0906a168) as upstream.zip. Run `python3 extract.py upstream.zip` and `python3 generators.py upstream.zip`, then the offline replay. The chosen list is explicit in extract.py. For each table the first Dia block ends at the first empty row. This is a convenience sample, not an exhaustive extraction.

Source attribution: FreeCAD Fasteners Workbench contributors, [revision 7e48c4e](https://github.com/shaise/FreeCAD_FastenersWB/tree/7e48c4e33ca441f99793f22a074e32de0906a168). The upstream files are distributed under the [GNU LGPL 2.1](LICENSE.upstream). The data extracts dimensions.csv and generators.csv select and reorganize the upstream fields and retain that license. Source paths and extraction scripts are supplied here. No ISO standards text is included.

中文复算说明：先按顺序运行上面的五个脚本。尺寸单位为毫米。空白预测计错，配对表中 hits 表示两行中答对的行数。比较两张来源表时，两张同时留出。系列、生成函数和设计血缘是三种不同分组。本实验没有测试视觉模型或推断商业数据泄漏。
