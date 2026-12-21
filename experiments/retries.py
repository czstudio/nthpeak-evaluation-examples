"""Nth Peak · Count exact retry outcomes on two explicit synthetic fixtures."""
from itertools import combinations
for name, rows in {
    "concentrated": ["1111"] * 2 + ["0000"] * 6,
    "distributed": ["1000", "0100", "0010", "0001"] * 2,
}.items():
    for k in range(1, 5):
        subsets = list(combinations(range(4), k))
        solved = sum(any(row[i] == "1" for i in s) for row in rows for s in subsets)
        print(name, k, solved / (len(rows) * len(subsets)))
