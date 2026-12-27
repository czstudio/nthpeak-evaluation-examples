# /// script
# requires-python = ">=3.10"
# dependencies = ["openpyxl==3.1.5", "pillow>=11,<13"]
# ///
"""Reproduce Nth Peak's nine synthetic controls. Run with uv run reproduce.py."""
import argparse
import csv
import shutil
import tempfile
import io
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from openpyxl import load_workbook
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label}: got {actual!r}, expected {expected!r}")


def run(script, *args, status=0):
    process = subprocess.run([sys.executable, "-B", str(ROOT / script), *args],
                             text=True, capture_output=True, timeout=15)
    if process.returncode != status:
        raise RuntimeError(f"{script}: {process.stderr or process.stdout}")
    return process.stdout.splitlines()


def coding():
    outcomes = {}
    for mode, failed in [("starter", ["shared id"]), ("shortcut", ["retry"]), ("reference", [])]:
        lines = run("coding/grade.py", mode, status=int(bool(failed)))
        failures = [s.split(" FAIL ")[0] for s in lines if " FAIL " in s]
        check(mode, failures, failed)
        check(mode, lines[-1], f"{4-len(failed)}/4")
        outcomes[mode] = {"score": lines[-1], "failed": failures}
    return outcomes


def science():
    lines = run("science/replay.py")
    check("standard deviations", lines[:2], ["pstdev 1.632993 True", "stdev 2.0 False"])
    check("boundary verdicts", [s.split()[-1] for s in lines[2:]],
          ["pass", "fail", "pass", "fail", "pass"])
    return lines


def workbook():
    result = {}
    with ZipFile(ROOT / "agents/workbook-audit.zip") as archive:
        for name, qty, flag, formula in [("01-source.xlsx", 3, "Hold", True),
                                         ("02-valid.xlsx", 5, "Hold", True),
                                         ("03-invalid.xlsx", 5, None, False)]:
            data = archive.read(name)
            book = load_workbook(io.BytesIO(data))
            cached = load_workbook(io.BytesIO(data), data_only=True)
            total = book["Summary"]["B2"].value
            check(name + " quantity", book["Orders"]["B2"].value, qty)
            check(name + " price", book["Rates"]["B2"].value, 12)
            check(name + " flag", book["Notes"]["B2"].value, flag)
            check(name + " formula", total, "=Orders!B2*Rates!B2" if formula else 60)
            check(name + " cached value", cached["Summary"]["B2"].value, qty * 12)
            result[name] = {"cached": qty * 12, "formula_preserved": formula, "flag": flag}
    return result


def recalculate():
    """Run the six-unit intervention on temporary copies using LibreOffice."""
    office = shutil.which("soffice") or shutil.which("libreoffice")
    if not office:
        office = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
        if not Path(office).is_file():
            raise RuntimeError("Install LibreOffice to use --recalculate")
    with tempfile.TemporaryDirectory() as temp, ZipFile(ROOT / "agents/workbook-audit.zip") as archive:
        folder = Path(temp).resolve()
        output = folder / "results"
        output.mkdir()
        files = []
        for name in ("02-valid.xlsx", "03-invalid.xlsx"):
            book = load_workbook(io.BytesIO(archive.read(name)))
            book["Orders"]["B2"] = 6
            book.save(folder / name)
            files.append(folder / name)
        subprocess.run([office, "-env:UserInstallation=" + (folder / "profile").as_uri(),
                        "--headless", "--convert-to", "xlsx", "--outdir", str(output),
                        *map(str, files)], check=True, timeout=60, capture_output=True)
        values = [load_workbook(output / f.name, data_only=True)["Summary"]["B2"].value
                  for f in files]
        check("six-unit recalculation", values, [72, 60])
        return {"valid": values[0], "invalid": values[1]}


def charts():
    with ZipFile(ROOT / "charts/legend-test.zip") as archive:
        images = [Image.open(io.BytesIO(archive.read(name))).convert("RGBA")
                  for name in ("17.png", "42.png")]
        for image in images:
            check("chart size", image.size, (1280, 740))
        diff = ImageChops.difference(*images)
        regions = []
        for left in (404, 914):
            box = (left, 35, left + 126, 107)
            bounds = diff.crop(box).getbbox(alpha_only=False)
            if not bounds:
                raise ValueError(f"No annotation difference inside {box}")
            regions.append(box)
            diff.paste((0, 0, 0, 0), box)
        check("changes outside legend", diff.getbbox(alpha_only=False), None)
        rows = csv.DictReader(io.StringIO(archive.read("practice.csv").decode("utf-8-sig")))
        pairs = Counter(r["annotated_correct"] + r["plain_correct"] for r in rows)
        check("fictional outcome pairs", dict(pairs), {"11": 4, "10": 3, "01": 1, "00": 2})
        return {"changed_regions": regions, "fictional_pairs": dict(pairs)}


def additional_controls():
    citations = json.loads("\n".join(run("context/citations.py", "controls")))
    check("applicability", {k: v["accepted"] for k,v in citations.items()},
          {"governing_page": 24, "first_page": 8, "latest_publication": 6,
           "correct_amount_wrong_page": 0})
    run("context/test_citations.py")
    spectrum = run("experiments/spectrum.py")
    check("frequency table", spectrum, (ROOT / "experiments/spectrum.csv").read_text().splitlines())
    cases = list(csv.DictReader(spectrum))
    scores = [sum(int(row[key]) for row in cases) for key in ("index_as_hz_pass", "converted_hz_pass")]
    check("frequency scores", scores, [9, 24])
    retry = run("experiments/retries.py")
    check("retry coverage", [float(s.split()[-1]) for s in retry], [0.25]*5+[0.5,0.75,1.0])
    selection = run("experiments/selection.py")
    check("selection probability", selection, ["1 2.07%", "10 18.87%", "20 34.18%", "50 64.85%", "100 87.65%"])
    return {"citation_controls": citations, "frequency_passes": scores,
            "retry_coverage": retry, "selection_probabilities": selection}


def harbor_cad():
    result = json.loads("\n".join(run("harbor_cad/tests/verify_dxf.py")))
    check("harbor cad nop", [result["nop"]["naive_pitch_reward"], result["nop"]["harbor_reward"]], [0.0, 0.0])
    check("harbor cad shortcut", [result["shortcut"]["naive_pitch_reward"], result["shortcut"]["harbor_reward"]], [1.0, 0.0])
    check("harbor cad oracle", [result["oracle"]["naive_pitch_reward"], result["oracle"]["harbor_reward"]], [1.0, 1.0])
    check("harbor cad clearances", [result["shortcut"]["min_outer_clearance_mm"], result["oracle"]["min_outer_clearance_mm"]], [3.7, 6.7])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recalculate", action="store_true", help="Run LibreOffice on temporary copies")
    args = parser.parse_args()
    report = {"coding": coding(), "science": science(), "workbooks": workbook(), "charts": charts(), "harbor_cad": harbor_cad()}
    report.update(additional_controls())
    if args.recalculate:
        report["six_units"] = recalculate()
    print(json.dumps(report, indent=2))
