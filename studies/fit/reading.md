# Methods and references

These references inform the audit design. All counts come from our synthetic fixtures.

## Why test equality explicitly? Relative tolerances, decimal conversion, rounding and machine spacing can move a boundary. Integer comparisons avoid those choices on this grid.

- <https://docs.python.org/3/tutorial/floatingpoint.html>
- <https://docs.python.org/3/library/decimal.html>
- <https://docs.python.org/3/library/math.html>
- <https://peps.python.org/pep-0485/>
- <https://docs.python.org/3/library/functions.html>
- <https://docs.python.org/3/library/fractions.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.isclose.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.round.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.finfo.html>
- <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/EPSILON>
- <https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html>
- <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/math/BigDecimal.html>
- <https://docs.pytest.org/en/stable/reference/reference.html>
- <https://hypothesis.readthedocs.io/en/latest/reference/strategies.html>

## Scale the value and the absolute tolerance together. SI prefix definitions and conversion tables.

- <https://www.nist.gov/pml/owm/metric-si-prefixes>
- <https://www.bipm.org/en/measurement-units/si-prefixes>
- <https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9>

## A gap requires a distance definition, fixed units and an explicit precision grid. A full permutation uses each part exactly once.

- <https://ezdxf.readthedocs.io/en/stable/dxfinternals/sections/header_section.html>
- <https://shapely.readthedocs.io/en/stable/reference/shapely.distance.html>
- <https://shapely.readthedocs.io/en/stable/reference/shapely.set_precision.html>
- <https://docs.python.org/3/library/itertools.html>

## Checking all pairs alone loses constraints on a whole assembly. Contrast interaction coverage and sampling without replacement.

- <https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software>
- <https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.hypergeom.html>
