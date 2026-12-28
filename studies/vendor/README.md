# Which drawing makes a missing check observable?

[English](https://www.nthpeak.tech/blog/ai-data-vendor-diligence-checklist#fourth-plate) · [中文](https://www.nthpeak.tech/zh/blog/ai-data-vendor-diligence-checklist#fourth-plate) · [Reading notes](reading.md)

Download drawings.zip, then inspect panel.csv. The first three are the starter, move-only edit and reference from the original public exercise, with descriptive names. The fourth expands the plate while retaining a 78 mm horizontal pitch. The remaining seven test specific changes. Run from this directory using Python 3.10+ with assertions enabled.

```sh
python3 grid.py
python3 controls.py
python3 logic.py
python3 proof.py
```

The scripts regenerate the CSV files and drawings.zip. draw.py and legacy.py are frozen copies of the v1.17.0 generator and verifier. We call build_dxf and verify_file directly. We did not run a Harbor container or benchmark another provider. The generated files use the example’s minimal ASCII DXF subset. Do not treat them as fabrication drawings.

## Legend

In grid.csv each dimensional integer is a count of tenths of a millimetre. The columns represent horizontal pitch, vertical pitch, diameter, width, height, opening width and opening height. Keep bits and surviving_masks as text when opening in a spreadsheet.

The eight bits, in order, are horizontal pitch, vertical pitch, diameter, horizontal wall, vertical wall, opening size, opening clearance and envelope. A one in a drawing means that condition passed. A one in a candidate mask means that condition is required. A mask accepts a drawing when every required bit is one. These are modeled omissions, not 256 separate implementations. pass_count in survivors.csv counts candidate masks consistent with every observation so far. distinct_signatures counts different response vectors among those candidates over all 6,912 drawings.

Only one grid point passes all eight checks. The dimensions are sufficiently separated that equality for the target sizes and a nominal envelope test agree here with the frozen verifier’s ±0.02 mm size bands and 0.02 mm envelope slack. This is not true on arbitrary inputs. See the [separate tolerance study](../tolerance). All centers are fixed, the opening is a rectangle and all grid holes lie beyond its corners. Units and structure are constant except for the four controls in extra.csv.

The walls_only column is modeled. pitch_only and full come from the original verifier. random.csv uses uniform sampling of negatives without replacement and counts samples covering all seven isolated failures. The two large integer columns are exact. proof.py checks them via a generating function. The seven masks with just one observable check omitted force seven distinct witnesses. The eighth check cannot fail alone here.

中文复算说明。图纸的八位字符串按横距、纵距、孔径、左右余量、上下余量、开口尺寸、开口余量、外形上限排列。用文本方式导入，保留前导零。候选规则只模拟漏掉整项检查，不能代表任意判分实现。样本是公开合成材料，不应进入私有验收集。
