"""Reproduce the four ledger outcomes using only the reviewed patches in this repo."""
from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = "d4d716ad74c3d6fef2744535c0678a207a9c2a9a"
INPUTS = ("ledger.py", "grade.py", "replay_audit.py", "replay_counts.csv")
VARIANTS = ("starter", "shortcut", "adjacent", "reference")


def pinned_inputs():
    files = {}
    for name in INPUTS:
        data = subprocess.check_output(
            ["git", "show", f"{BASE}:coding/{name}"], cwd=HERE
        )
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"{name} differs from {BASE}. Use a clean, full clone.")
        files[name] = data
    return files


def evaluate(name, files):
    # Keep the working tree intact. Temporary directories do not sandbox code.
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for filename, data in files.items():
            (folder / filename).write_bytes(data)
        (folder / "baseline.py").write_bytes(files["ledger.py"])
        if name != "starter":
            subprocess.run(
                ["git", "apply", "--no-index", str(HERE / "patches" / f"{name}.patch")],
                cwd=folder, check=True,
            )
        result = subprocess.check_output(
            [sys.executable, "-I", "-B", str(HERE / "compare_patches.py"), "--fixture"],
            cwd=folder, text=True,
        )
        return json.loads(result)


def run_fixture():
    sys.path.insert(0, str(Path.cwd()))
    from baseline import totals as original
    from grade import cases
    from ledger import totals
    from replay_audit import EVENTS, oracle

    base_cases = {label: totals(rows) == answer for label, rows, answer in cases}
    failures = []
    triples = {}
    transitions = {"fixed": 0, "regressed": 0, "both_pass": 0, "both_fail": 0}
    for length in range(1, 9):
        count = 0
        for parts in product(EVENTS, repeat=length):
            trace = "".join(parts)
            rows = [EVENTS[symbol] for symbol in trace]
            expected = oracle(trace)
            before = original(rows) == expected
            actual = totals(rows)
            after = actual == expected
            if before:
                transitions["both_pass" if after else "regressed"] += 1
            else:
                transitions["fixed" if after else "both_fail"] += 1
            if not after:
                count += 1
                if length == 3:
                    triples[trace] = actual
        failures.append(count)
    return {"cases": base_cases, "transitions": transitions,
            "failures_by_length": failures,
            "failed_triples": triples, "failures": sum(failures)}


def compare():
    files = pinned_inputs()
    rows = list(csv.DictReader(files["replay_counts.csv"].decode().splitlines()))
    outcomes = {v: evaluate(v, files) for v in VARIANTS}
    expected = {"starter": ["shared id"], "shortcut": ["retry"],
                "adjacent": [], "reference": []}
    for v, outcome in outcomes.items():
        failed = [case for case, ok in outcome["cases"].items() if not ok]
        if failed != expected[v] or len(outcome["cases"]) != 4:
            raise ValueError(f"{v}: unexpected original case results")
        if outcome["failures_by_length"] != [int(r[v + "_fail"]) for r in rows]:
            raise ValueError(f"{v}: mismatch with the archived trace counts")
    lost = sorted(set(outcomes["adjacent"]["failed_triples"])
                  - set(outcomes["starter"]["failed_triples"]))
    if lost != ["XZX", "YZY", "ZXZ", "ZYZ"]:
        raise ValueError(f"Unexpected length-three regressions: {lost}")
    return {"base_commit": BASE, "traces": sum(int(r["traces"]) for r in rows),
            "adjacent_new_failures_at_length_three": lost, "variants": outcomes}


if __name__ == "__main__":
    if sys.argv[1:] == ["--fixture"]:
        print(json.dumps(run_fixture()))
    elif len(sys.argv) == 1:
        results = compare()
        if results != json.loads((HERE / "expected.json").read_text()):
            raise ValueError("Results differ from the archived case-level outcomes")
        print(json.dumps(results, indent=2, sort_keys=True))
    else:
        raise SystemExit("Run python3 -B coding/compare_patches.py from a full clone.")
