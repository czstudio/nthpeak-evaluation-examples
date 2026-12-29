"""Run from this directory with python3 -B -m unittest -v."""
import csv
import itertools
import json
import unittest
from fractions import Fraction
from pathlib import Path
from sample import allocate, audit
from sensitivity import scenarios

manifest = Path("manifest.csv").read_bytes()
outcomes = Path("outcomes.csv").read_bytes()


class TestSampling(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(audit(manifest, 6, 17, outcomes),
                         json.loads(Path("expected.json").read_text()))

    def test_every_defect_placement(self):
        with Path("sensitivity.csv").open(newline="") as f:
            rows = list(csv.reader(f))[1:]
        self.assertEqual(rows, [list(map(str, r)) for r in scenarios()])
        self.assertEqual(len(rows), 6)
        self.assertEqual({r[2] for r in rows}, {"1/5", "3/20", "1/20"})
        self.assertEqual({r[-1] for r in rows}, {"1/20"})

    def test_budget_and_capacity(self):
        for values in itertools.product(range(1, 7), repeat=3):
            sizes = dict(zip("abc", values))
            for budget in range(3, sum(values)+1):
                chosen = allocate(sizes, budget)
                self.assertEqual(sum(chosen.values()), budget)
                self.assertTrue(all(1 <= chosen[k] <= v for k, v in sizes.items()))

    def test_invalid_inputs(self):
        for bad in [b"", manifest + b"docs01,docs\n", manifest + b"new,\n"]:
            with self.assertRaises(ValueError):
                audit(bad, 6, 17)
        for budget in (0, 2, 21):
            with self.assertRaises(ValueError):
                audit(manifest, budget, 17)
        for bad in [outcomes.replace(b"docs01", b"substitute"), outcomes + b"extra,1\n",
                    outcomes.replace(b",1", b",2"), outcomes.split(b"docs01")[0]]:
            with self.assertRaises(ValueError):
                audit(manifest, 6, 17, bad)

    def test_exhaustive_weighting(self):
        # All 2 x 3 possible draws under a one-per-group design.
        data = b"task_id,repository\na,A\nb,A\nc,B\nd,B\ne,B\n"
        draws = {}
        for seed in range(100):
            pair = tuple(r["ids"][0] for r in audit(data, 2, seed)["repositories"])
            draws[pair] = seed
        self.assertEqual(set(draws), set(itertools.product("ab", "cde")))
        for labels in itertools.product((0, 1), repeat=5):
            population = dict(zip("abcde", labels))
            estimates = []
            for ids, seed in draws.items():
                raw = "task_id,defect\n" + "".join(f"{i},{population[i]}\n" for i in ids)
                result = audit(data, 2, seed, raw.encode())
                low, high = result["possible_total_defects"]
                self.assertLessEqual(low, sum(labels))
                self.assertGreaterEqual(high, sum(labels))
                estimates.append(Fraction(result["estimated_population_fraction"]))
            self.assertEqual(sum(estimates) / 6, Fraction(sum(labels), 5))
