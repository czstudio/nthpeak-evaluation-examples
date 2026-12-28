# When 80.02 passes and 40.02 fails

[English](https://www.nthpeak.tech/blog/harbor-cad-dxf-clearance-verifier#last-micron) · [中文](https://www.nthpeak.tech/zh/blog/harbor-cad-dxf-clearance-verifier#last-micron) · [Numerical references](reading.md)

Run from this directory with Python 3.10+ and assertions enabled on a binary64 Python build. Only the standard library is needed. The commands regenerate the tables in place.

```sh
python3 sweep.py
python3 boundary.py
python3 independent.py
python3 spacing.py
python3 fine.py
```

- draw.py and legacy.py preserve the v1.17.0 generator and verifier. revised.py contains the revised circle reader used in the v1.18.0 exercise. The study calls these modules by function. It does not require a container or CAD application.
- sweep.csv records micrometre offsets from 80, 40 and 6.60 mm. exact is the independent integer prediction for these particular centered rectangular drawings. original and revised are file verdicts. loose and decimal are arithmetic comparisons after the legacy pitch reporting step and with the formatted diameter taken from the generator. They are illustrative arithmetic controls, **not** full file readers.
- boundary.csv isolates each dimension and records the binary64 residual. corners.csv varies both outer dimensions at once. independent.py parses text as rational numbers and verifies the primary 12,167 plus 135 corner drawings. It assumes this restricted file layout and the known envelope.
- spacing.csv tests individual dimensions and counts combinations by multiplication, using the 100 × 60 mm plate. The outer and inner clearances exceed six throughout the allowed band. This does not give a real-world failure frequency.
- fine.csv directly edits the original coordinate tokens to preserve additional digits. The padded_float control compares a nominal dimension plus the signed offset converted to binary64, with 1e-9 mm of extra allowance. x and y denote pitches, d denotes diameter. Only legacy and revised are complete file verdicts.

The change reads center and radius fields as decimal strings before checking pitch and diameter. The four-hole grouping is stricter for nearly aligned coordinates. Existing outer rectangle and clearance conventions are unchanged. The drawings are illustrative. No material strength or manufacturing qualification was evaluated.

中文说明。偏差单位是微米，图纸单位是毫米，端点包含在内。主表逐张读取文件，步长表按各方向通过数相乘。请在上面的适用几何范围内解释结果，不要把合成网格的误拒比例当成真实模型的失分比例。
