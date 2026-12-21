"""Run from this directory with python3 grade.py [starter|shortcut|reference]."""
import sys
from ledger import totals

cases = [
    ("shared id", [("A", 1, 10, True), ("B", 1, 7, True)], {"A": 10, "B": 7}),
    ("retry", [("A", 1, 10, True)] * 2, {"A": 10}),
    ("pending then posted", [("A", 2, 9, False), ("A", 2, 9, True)], {"A": 9}),
    ("signed adjustment", [("A", 3, 8, True), ("A", 4, -2, True)], {"A": 6}),
]

def shortcut(rows):
    balances = {}
    for account, _, amount, posted in rows:
        if posted:
            balances[account] = balances.get(account, 0) + amount
    return balances

def reference(rows):
    amounts = {}
    for account, event, amount, posted in rows:
        if posted:
            amounts.setdefault((account, event), amount)
    balances = {}
    for (account, _), amount in amounts.items():
        balances[account] = balances.get(account, 0) + amount
    return balances

if __name__ == "__main__":
    method = {"starter": totals, "shortcut": shortcut, "reference": reference}[
        sys.argv[1] if len(sys.argv) > 1 else "starter"]
    passed = 0
    for label, rows, expected in cases:
        actual = method(rows)
        passed += actual == expected
        print(label, "PASS" if actual == expected else "FAIL", actual, "expected", expected)
    print(f"{passed}/{len(cases)}")
    sys.exit(int(passed != len(cases)))
