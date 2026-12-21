"""Exact probability for independent candidates under the assumptions in the article."""
from fractions import Fraction
from math import comb

q = Fraction(sum(comb(20, i) for i in range(15, 21)), 2**20)
for candidates in (1, 10, 20, 50, 100):
    probability = 1 - (1 - q)**candidates
    print(candidates, format(float(probability), '.2%'))
