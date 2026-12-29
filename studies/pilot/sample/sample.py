"""Draw a repository-stratified audit and score its original IDs. Standard library only."""
import argparse
import csv
import hashlib
import io
import json
import random
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def read_rows(raw, fields):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    if reader.fieldnames != fields:
        raise ValueError("expected CSV header " + ",".join(fields))
    result = {}
    for row in reader:
        if None in row or any(not v or v != v.strip() for v in row.values()):
            raise ValueError("malformed row, missing value or surrounding whitespace")
        key, value = (row[f] for f in fields)
        if key in result:
            raise ValueError("duplicate task ID")
        result[key] = value
    if not result:
        raise ValueError("empty CSV")
    return result


def allocate(sizes, budget):
    total, groups = sum(sizes.values()), len(sizes)
    if not groups <= budget <= total:
        raise ValueError(f"budget must be between {groups} and {total}")
    if budget == total:
        return dict(sizes)
    # Reserve one per repository. Divide the rest by remaining capacity.
    shares = {k: divmod((budget - groups) * (v - 1), total - groups)
              for k, v in sizes.items()}
    counts = {k: 1 + v[0] for k, v in shares.items()}
    order = sorted(sizes, key=lambda k: (-shares[k][1], k))
    for k in order[:budget - sum(counts.values())]:
        counts[k] += 1
    return counts


def audit(raw, budget, seed, outcomes=None):
    tasks = read_rows(raw, ["task_id", "repository"])
    groups = defaultdict(list)
    for task, repo in sorted(tasks.items()):
        groups[repo].append(task)
    sizes = {k: len(v) for k, v in groups.items()}
    counts = allocate(sizes, budget)
    rng = random.Random(seed)
    draw = {k: sorted(rng.sample(groups[k], counts[k])) for k in sorted(groups)}
    result = dict(manifest_sha256=hashlib.sha256(raw).hexdigest(), seed=seed,
                  population=len(tasks), budget=budget, repositories=[])
    if outcomes is not None:
        labels = read_rows(outcomes, ["task_id", "defect"])
        if set(labels) != {i for ids in draw.values() for i in ids}:
            raise ValueError("score exactly the original draw, without replacements")
        if set(labels.values()) - {"0", "1"}:
            raise ValueError("defect must be 0 or 1")
        weighted = Fraction()
    for k, ids in draw.items():
        record = dict(repository=k, population=sizes[k], sampled=len(ids), ids=ids)
        if outcomes is not None:
            record["defects"] = sum(int(labels[i]) for i in ids)
            weighted += Fraction(sizes[k] * record["defects"], len(tasks) * len(ids))
        result["repositories"].append(record)
    if outcomes is not None:
        observed = sum(map(int, labels.values()))
        result["unweighted_sample_fraction"] = str(Fraction(observed, budget))
        # Logical bounds if every unobserved task passes or every one fails.
        result["possible_total_defects"] = [observed, observed + len(tasks) - budget]
        result["estimated_population_fraction"] = str(weighted)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("budget", type=int)
    parser.add_argument("seed", type=int)
    parser.add_argument("--outcomes", type=Path)
    args = parser.parse_args()
    try:
        result = audit(args.manifest.read_bytes(), args.budget, args.seed,
                       args.outcomes.read_bytes() if args.outcomes else None)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
