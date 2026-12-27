"""Exact coverage of a uniform sample without replacement. Python 3.8+."""
import csv
from math import comb
from pathlib import Path
from fractions import Fraction
from itertools import combinations


def coverage(sizes, n):
    total = sum(sizes)
    if not sizes or min(sizes) < 1 or not 0 <= n <= total:
        raise ValueError("Check group counts and sample size")
    denominator = comb(total, n)

    def miss(count):
        return Fraction(comb(total - count, n), denominator)

    expected = sum(1 - miss(x) for x in sizes)
    # Inclusion-exclusion over subsets of groups missed by the sample.
    complete = sum((-1)**k * miss(sum(subset)) for k in range(len(sizes)+1)
                   for subset in combinations(sizes, k))
    return expected, complete


if __name__ == "__main__":
    with (Path(__file__).parent.parent / "swebench/by-repo.csv").open() as f:
        sizes = [int(row["n"]) for row in csv.DictReader(f)]
    assert sum(sizes) == 500 and len(sizes) == 12
    assert coverage([2, 1], 2) == (Fraction(5, 3), Fraction(2, 3))
    assert coverage(sizes, 11)[1] == 0 and coverage(sizes, 500) == (12, 1)
    print("draw,expected_repos,all_12_percent")
    for n in [12, 20, 50, 100, 250, 475, 476, 477, 500]:
        expected, complete = coverage(sizes, n)
        print(f"{n},{float(expected):.4f},{float(complete)*100:.8f}")
