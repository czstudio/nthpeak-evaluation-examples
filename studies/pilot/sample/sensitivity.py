"""Move one defect through the six sampled IDs, then enumerate all possible draws.

Run with python3 -B sensitivity.py. The bundled 20-task synthetic manifest
is intentionally small. This is an exact calculation, not a simulation.
"""
import csv
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path

from sample import audit, read_rows


def scenarios():
    raw = Path(__file__).with_name("manifest.csv").read_bytes()
    tasks = read_rows(raw, ["task_id", "repository"])
    draw = audit(raw, 6, 17)["repositories"]
    ids = [i for r in draw for i in r["ids"]]
    groups = {name: sorted(i for i, repo in tasks.items() if name == repo)
              for name in ("core", "ui", "docs")}
    # Independent check of the fixed design, including the singleton census.
    sizes = {"core": 4, "ui": 1, "docs": 1}
    assert {r["repository"]: r["sampled"] for r in draw} == sizes
    assert [len(group) for group in groups.values()] == [16, 3, 1]
    possible = product(*(combinations(group, sizes[name])
                         for name, group in groups.items()))
    hits = dict.fromkeys(ids, 0)
    count = 0
    for parts in possible:
        count += 1
        for part in parts:
            for i in part:
                if i in hits:
                    hits[i] += 1
    assert count == comb(16, 4) * comb(3, 1) * comb(1, 1) == 5460
    for bad in ids:
        # Experiment A observes only the six inspected tasks.
        outcomes = "task_id,defect\n" + "".join(f"{i},{int(i == bad)}\n" for i in ids)
        score = audit(raw, 6, 17, outcomes.encode())
        estimate = Fraction(score["estimated_population_fraction"])
        assert score["possible_total_defects"] == [1, 15]
        assert score["unweighted_sample_fraction"] == "1/6"
        # Experiment B assumes exactly this task fails across the entire lot.
        # The weighted estimate is zero whenever that task is absent.
        inclusion = Fraction(hits[bad], count)
        assert inclusion == Fraction(sizes[tasks[bad]], len(groups[tasks[bad]]))
        assert inclusion * estimate == Fraction(1, len(tasks))
        yield (bad, "1/6", str(estimate), hits[bad], count, str(inclusion * estimate))


if __name__ == "__main__":
    import sys
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["failed_id", "sample_fraction", "weighted_estimate",
                     "draws_containing_id", "possible_draws", "mean_if_only_defect_in_lot"])
    writer.writerows(scenarios())
