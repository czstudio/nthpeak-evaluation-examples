"""Recompute the worked example and all five synthetic boundary checks."""
import csv
from pathlib import Path
from statistics import pstdev, stdev

for function, expected in [(pstdev, True), (stdev, False)]:
    result = function([2, 4, 6])
    passed = abs(result - (8 / 3) ** 0.5) <= 0.001
    print(function.__name__, round(result, 6), passed)
    if passed != expected:
        raise ValueError(function.__name__)

with Path(__file__).with_name("near-zero-tests.csv").open(encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
if len(rows) != 5:
    raise ValueError("Expected five controls")
for row in rows:
    ref = float(row["reference_nA"])
    limit = max(2, abs(ref) * 0.01)
    error = abs(float(row["prediction_nA"]) - ref)
    verdict = "pass" if error <= limit else "fail"
    print(row["case"], verdict)
    if (error, limit, verdict) != (float(row["absolute_error_nA"]), float(row["limit_nA"]), row["expected"]):
        raise ValueError(row["case"])
