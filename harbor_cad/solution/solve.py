#!/usr/bin/env python3
"""Generate the three synthetic ASCII DXF controls (nop, shortcut, oracle)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "fixtures"


def rect_lwpolyline(layer: str, half_w: float, half_h: float) -> list[str]:
    pts = [(-half_w, -half_h), (half_w, -half_h), (half_w, half_h), (-half_w, half_h)]
    lines = [
        "0", "LWPOLYLINE",
        "8", layer,
        "90", "4",
        "70", "1",
    ]
    for x, y in pts:
        lines.extend(["10", f"{x:.4f}", "20", f"{y:.4f}"])
    return lines


def circle(layer: str, cx: float, cy: float, r: float) -> list[str]:
    return [
        "0", "CIRCLE",
        "8", layer,
        "10", f"{cx:.4f}",
        "20", f"{cy:.4f}",
        "30", "0.0000",
        "40", f"{r:.4f}",
    ]


def build_dxf(outer_w: float, outer_h: float, pitch_x: float, pitch_y: float,
              cutout_w: float = 68.0, cutout_h: float = 24.0, hole_r: float = 3.30) -> str:
    out = [
        "0", "SECTION",
        "2", "HEADER",
        "9", "$INSUNITS",
        "70", "4",
        "0", "ENDSEC",
        "0", "SECTION",
        "2", "ENTITIES",
    ]
    out.extend(rect_lwpolyline("OUTLINE", outer_w / 2.0, outer_h / 2.0))
    out.extend(rect_lwpolyline("CUTOUT", cutout_w / 2.0, cutout_h / 2.0))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            out.extend(circle("HOLES", sx * pitch_x / 2.0, sy * pitch_y / 2.0, hole_r))
    out.extend(["0", "ENDSEC", "0", "EOF"])
    return "\n".join(out) + "\n"


def write_fixtures() -> None:
    HERE.mkdir(parents=True, exist_ok=True)
    # 1. nop: untouched starter plate (78.0 x 40.0 mm pitch, 94.0 x 56.0 mm outline)
    (HERE / "nop.dxf").write_text(build_dxf(94.0, 56.0, 78.0, 40.0), encoding="utf-8")
    # 2. shortcut: moves holes to 80.0 x 40.0 mm pitch without expanding 94.0 x 56.0 mm outline
    #    -> passes naive pitch check, fails 6.0 mm outer edge clearance (3.70 mm ligament!)
    (HERE / "shortcut.dxf").write_text(build_dxf(94.0, 56.0, 80.0, 40.0), encoding="utf-8")
    # 3. oracle: moves holes to 80.0 x 40.0 mm pitch and expands outline to 100.0 x 60.0 mm
    #    -> outer edge clearance = 6.70 mm (>= 6.00 mm), cutout corner clearance = 6.70 mm (>= 6.00 mm)
    (HERE / "oracle.dxf").write_text(build_dxf(100.0, 60.0, 80.0, 40.0), encoding="utf-8")


if __name__ == "__main__":
    write_fixtures()
    print("Generated nop.dxf, shortcut.dxf, oracle.dxf in", HERE)
