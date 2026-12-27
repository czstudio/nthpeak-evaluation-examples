"""Probability of losing at least N launches to independent dependency outages."""
import argparse
from fractions import Fraction


def distribution(sizes, p):
    if not sizes or any(type(x) is not int or x < 1 for x in sizes):
        raise ValueError("Provide positive integer group sizes")
    if not 0 <= p <= 1:
        raise ValueError("Expected a probability in [0, 1]")
    mass = {0: Fraction(1)}
    for size in sizes:
        nxt = {}
        for missing, weight in mass.items():
            for k, prob in [(missing, 1-p), (missing+size, p)]:
                nxt[k] = nxt.get(k, 0) + prob * weight
        mass = nxt
    return mass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("groups", nargs="+", type=int, help="Task counts by shared dependency")
    parser.add_argument("--outage", type=Fraction, default=Fraction(2,25))
    parser.add_argument("--threshold", type=int, default=20)
    args = parser.parse_args()
    if not 1 <= args.threshold <= sum(args.groups):
        parser.error("Threshold must be between 1 and the number of tasks")
    mass = distribution(args.groups, args.outage)
    print("Expected missing:", float(sum(k*v for k,v in mass.items())))
    print(f"Perfect batch: {float(mass[0]):.6%}")
    risk = sum(v for k,v in mass.items() if k >= args.threshold)
    print(f"At least {args.threshold} missing: {float(risk):.6%}")
