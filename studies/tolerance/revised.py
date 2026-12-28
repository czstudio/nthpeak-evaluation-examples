#!/usr/bin/env python3
"""Deterministic Harbor CAD verifier for DXF mounting plate pitch & wall clearance."""
from __future__ import annotations

import json
import math
from decimal import Decimal
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "fixtures"


def parse_ascii_dxf(text: str) -> dict:
    raw = [line.strip() for line in text.splitlines() if line.strip() != ""]
    pairs = [(int(raw[i]), raw[i + 1]) for i in range(0, len(raw) - 1, 2)]

    insunits = None
    polylines: dict[str, list[dict]] = {}
    circles: list[dict] = []

    i = 0
    in_entities = False
    while i < len(pairs):
        code, val = pairs[i]
        if code == 0 and val == "SECTION" and i + 1 < len(pairs) and pairs[i + 1] == (2, "ENTITIES"):
            in_entities = True
            i += 2
            continue
        if code == 0 and val == "ENDSEC":
            in_entities = False
            i += 1
            continue
        if not in_entities and code == 9 and val == "$INSUNITS" and i + 1 < len(pairs):
            insunits = int(pairs[i + 1][1])
            i += 2
            continue
        if in_entities and code == 0 and val == "LWPOLYLINE":
            layer = ""
            closed = False
            pts: list[tuple[float, float]] = []
            cur_x: float | None = None
            i += 1
            while i < len(pairs) and pairs[i][0] != 0:
                c, v = pairs[i]
                if c == 8:
                    layer = v
                elif c == 70:
                    closed = bool(int(v) & 1)
                elif c == 10:
                    cur_x = float(v)
                elif c == 20 and cur_x is not None:
                    pts.append((cur_x, float(v)))
                    cur_x = None
                i += 1
            polylines.setdefault(layer, []).append({"closed": closed, "points": pts})
            continue
        if in_entities and code == 0 and val == "CIRCLE":
            layer = ""
            cx = cy = r = Decimal(0)
            i += 1
            while i < len(pairs) and pairs[i][0] != 0:
                c, v = pairs[i]
                if c == 8:
                    layer = v
                elif c == 10:
                    cx = Decimal(v)
                elif c == 20:
                    cy = Decimal(v)
                elif c == 40:
                    r = Decimal(v)
                i += 1
            circles.append({"layer": layer, "cx": cx, "cy": cy, "r": r})
            continue
        i += 1

    return {"insunits": insunits, "polylines": polylines, "circles": circles}


def axis_rect_bounds(poly: dict) -> tuple[float, float, float, float] | None:
    if not poly["closed"] or len(poly["points"]) != 4:
        return None
    xs = sorted({round(p[0], 4) for p in poly["points"]})
    ys = sorted({round(p[1], 4) for p in poly["points"]})
    if len(xs) != 2 or len(ys) != 2:
        return None
    return xs[0], xs[1], ys[0], ys[1]


def verify_file(path: Path) -> dict:
    parsed = parse_ascii_dxf(path.read_text(encoding="utf-8"))
    holes = [c for c in parsed["circles"] if c["layer"] == "HOLES"]

    # Check 1: Naive pitch-and-diameter check (what weak verifiers check)
    # Compare decimal tokens before rounding for display. Clearance math below is unchanged.
    xs = sorted({h["cx"] for h in holes})
    ys = sorted({h["cy"] for h in holes})
    radii_ok = len(holes) == 4 and all(abs(2 * h["r"] - Decimal("6.60")) <= Decimal("0.02") for h in holes)
    pitch_x = (xs[-1] - xs[0]) if len(xs) == 2 else 0.0
    pitch_y = (ys[-1] - ys[0]) if len(ys) == 2 else 0.0
    centered_holes = len(xs) == 2 and len(ys) == 2 and abs(xs[0] + xs[1]) <= Decimal("0.02") and abs(ys[0] + ys[1]) <= Decimal("0.02")
    naive_pass = (
        radii_ok
        and centered_holes
        and abs(pitch_x - 80) <= Decimal("0.02")
        and abs(pitch_y - 40) <= Decimal("0.02")
    )

    # Check 2: Full Harbor deterministic DRC & geometric invariant verification
    units_ok = parsed["insunits"] == 4
    outlines = parsed["polylines"].get("OUTLINE", [])
    cutouts = parsed["polylines"].get("CUTOUT", [])
    outer_box = axis_rect_bounds(outlines[0]) if len(outlines) == 1 else None
    inner_box = axis_rect_bounds(cutouts[0]) if len(cutouts) == 1 else None

    envelope_ok = False
    cutout_preserved = False
    min_outer_clearance = 0.0
    min_cutout_clearance = 0.0

    if outer_box and inner_box and len(holes) == 4:
        ox0, ox1, oy0, oy1 = outer_box
        ix0, ix1, iy0, iy1 = inner_box
        outer_w, outer_h = ox1 - ox0, oy1 - oy0
        inner_w, inner_h = ix1 - ix0, iy1 - iy0
        outer_centered = abs(ox0 + ox1) <= 0.02 and abs(oy0 + oy1) <= 0.02
        inner_centered = abs(ix0 + ix1) <= 0.02 and abs(iy0 + iy1) <= 0.02
        envelope_ok = outer_centered and outer_w <= 104.02 and outer_h <= 64.02
        cutout_preserved = (
            inner_centered
            and abs(inner_w - 68.00) <= 0.02
            and abs(inner_h - 24.00) <= 0.02
        )

        outer_clearances = []
        cutout_clearances = []
        for h in holes:
            cx, cy, r = float(h["cx"]), float(h["cy"]), float(h["r"])
            d_outer = min(cx - ox0, ox1 - cx, cy - oy0, oy1 - cy) - r
            dx_in = max(ix0 - cx, 0.0, cx - ix1)
            dy_in = max(iy0 - cy, 0.0, cy - iy1)
            if ix0 < cx < ix1 and iy0 < cy < iy1:
                d_cutout = -min(cx - ix0, ix1 - cx, cy - iy0, iy1 - cy) - r
            else:
                d_cutout = math.hypot(dx_in, dy_in) - r
            outer_clearances.append(round(d_outer, 4))
            cutout_clearances.append(round(d_cutout, 4))
        min_outer_clearance = min(outer_clearances)
        min_cutout_clearance = min(cutout_clearances)

    clearance_ok = min_outer_clearance >= 6.00 - 1e-6 and min_cutout_clearance >= 6.00 - 1e-6
    harbor_pass = bool(units_ok and naive_pass and envelope_ok and cutout_preserved and clearance_ok)

    return {
        "pitch_mm": [round(float(pitch_x), 4), round(float(pitch_y), 4)],
        "min_outer_clearance_mm": round(min_outer_clearance, 4),
        "min_cutout_clearance_mm": round(min_cutout_clearance, 4),
        "cutout_preserved": cutout_preserved,
        "envelope_ok": envelope_ok,
        "naive_pitch_reward": 1.0 if naive_pass else 0.0,
        "harbor_reward": 1.0 if harbor_pass else 0.0,
    }


def run_all_controls() -> dict:
    if not (FIXTURES / "oracle.dxf").exists():
        from importlib.machinery import SourceFileLoader
        mod = SourceFileLoader("solve", str(ROOT / "solution" / "solve.py")).load_module()
        mod.write_fixtures()
    results = {mode: verify_file(FIXTURES / f"{mode}.dxf") for mode in ("nop", "shortcut", "oracle")}
    assert results["nop"]["harbor_reward"] == 0.0 and results["nop"]["naive_pitch_reward"] == 0.0
    assert results["shortcut"]["naive_pitch_reward"] == 1.0 and results["shortcut"]["harbor_reward"] == 0.0
    assert results["oracle"]["naive_pitch_reward"] == 1.0 and results["oracle"]["harbor_reward"] == 1.0
    return results


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] in ("nop", "shortcut", "oracle"):
        res = run_all_controls()[sys.argv[1]]
        print(json.dumps(res, indent=2))
        sys.exit(0 if res["harbor_reward"] == 1.0 else 1)
    if len(sys.argv) == 2:
        res = verify_file(Path(sys.argv[1]))
        print(json.dumps(res, indent=2))
        sys.exit(0 if res["harbor_reward"] == 1.0 else 1)
    print(json.dumps(run_all_controls(), indent=2))
