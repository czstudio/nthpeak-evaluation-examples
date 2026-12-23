"""Enumerate posted-event traces. Run with Python 3.10+ from the repository root."""
import csv
import sys
from itertools import product
from grade import cases, reference, shortcut
from ledger import totals

EVENTS = {"X": ("A", 1, 10, True), "Y": ("B", 1, 7, True),
          "Z": ("A", 2, -2, True)}

def adjacent(rows):
    last = None
    result = {}
    for account, event, amount, posted in rows:
        if not posted or last == (account, event):
            continue
        last = (account, event)
        result[account] = result.get(account, 0) + amount
    return result

def oracle(trace):
    result = {}
    if "X" in trace or "Z" in trace:
        result["A"] = 10 * ("X" in trace) - 2 * ("Z" in trace)
    if "Y" in trace:
        result["B"] = 7
    return result

def audit():
    methods = [totals, shortcut, adjacent, reference]
    scores = [sum(fn(rows) == expected for _, rows, expected in cases) for fn in methods]
    if scores != [3, 3, 4, 4]:
        raise ValueError(scores)
    for n in range(1, 9):
        failures = [0] * len(methods)
        first = ""
        for parts in product(EVENTS, repeat=n):
            trace = "".join(parts)
            rows = [EVENTS[c] for c in parts]
            expected = oracle(trace)
            for i, fn in enumerate(methods):
                if fn(rows) != expected:
                    failures[i] += 1
                    if i == 2 and not first:
                        first = trace
        # A passing adjacent-only trace has 1 to 3 runs of distinct symbols.
        good = 3 + 6 * (n - 1) + 3 * (n - 1) * (n - 2)
        if failures[2] != 3**n - good or failures[3]:
            raise ValueError((n, failures))
        yield [n, 3**n, *failures, first]

if __name__ == "__main__":
    report = csv.writer(sys.stdout, lineterminator="\n")
    report.writerow(["length", "traces", "starter_fail", "shortcut_fail",
                     "adjacent_fail", "reference_fail", "first_adjacent_failure"])
    report.writerows(audit())
