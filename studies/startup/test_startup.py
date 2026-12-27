import csv
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path
from startup import distribution


class Startup(unittest.TestCase):
    def test_table(self):
        folder = Path(__file__).parent
        actual = subprocess.check_output([sys.executable, str(folder/'table.py')], text=True)
        self.assertEqual(actual, (folder/'risks.csv').read_text())
        rows = list(csv.DictReader(actual.splitlines()))
        self.assertEqual(len(rows), 72)
        for row in rows:
            sizes = [int(row['tasks_per_dependency'])] * int(row['dependencies'])
            mass = distribution(sizes, Fraction(2,25))
            self.assertEqual(sum(mass.values()), 1)
            self.assertEqual(sum(k*v for k,v in mass.items()), 8)
            self.assertEqual(float(mass[0]), float(row['probability_perfect_run']))
            risk = sum(v for k,v in mass.items() if k >= int(row['loss_threshold']))
            self.assertEqual(float(risk), float(row['probability_at_least_threshold']))

    def test_unequal(self):
        self.assertEqual(distribution([1,2], Fraction(1,2)), {k:Fraction(1,4) for k in range(4)})
        self.assertEqual(distribution([1,2], 0)[0], 1)
        self.assertEqual(distribution([1,2], 1)[3], 1)

    def test_invalid(self):
        for sizes, p in [([],0),([0],1),([1],2),([1],-1)]:
            with self.assertRaises(ValueError):
                distribution(sizes,p)
