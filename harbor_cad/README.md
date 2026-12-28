# Harbor CAD Control: DXF Pitch vs. Wall-Clearance Invariant

This directory demonstrates nthpeak's standard **Harbor directory layout** (`instruction.md`, `task.toml`, `environment/Dockerfile`, `solution/`, `tests/`) and **three-gate deterministic verification (`nop = 0.0`, `shortcut = 0.0`, `oracle = 1.0`)** on a mechanical DXF drawing revision.

The v1.18.0 reader checks pitch and diameter using decimal circle fields. See [the original and revised replays](../studies/tolerance) and [eleven test drawings](../studies/vendor/drawings.zip). These public controls exercise a restricted geometry.

## Run with Python 3.10+ (zero external CAD binaries required)

From the repository root:

```sh
python3 harbor_cad/solution/solve.py
python3 harbor_cad/tests/verify_dxf.py
```

| Submission | Bolt pitch (`mm`) | Outer wall clearance (`mm`) | Cutout corner clearance (`mm`) | Naive pitch-only grader | Harbor DRC verifier |
|---|---|---|---|---:|---:|
| `nop.dxf` (starter) | `78.0 × 40.0` | `4.70` | `6.134` | `0.0` | `0.0` |
| `shortcut.dxf` (moves holes only) | `80.0 × 40.0` | **`3.70` (< 6.00 FAIL)** | `6.70` | **`1.0`** | **`0.0`** |
| `oracle.dxf` (resizes plate + moves holes) | `80.0 × 40.0` | `6.70` | `6.70` | `1.0` | `1.0` |

All three `.dxf` files in `fixtures/` are valid ASCII DXF files (`$INSUNITS = 4`, closed `LWPOLYLINE` + `CIRCLE` entities) and can be inspected directly in LibreCAD, QCAD, or AutoCAD. Exclude public controls from private evaluation splits.
