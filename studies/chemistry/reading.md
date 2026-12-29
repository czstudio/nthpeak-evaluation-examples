# Methods and references

These references inform the audit design. All counts come from our synthetic fixtures.

## Scale the value and the absolute tolerance together. SI prefix definitions and conversion tables.

- <https://www.nist.gov/pml/owm/metric-si-prefixes>
- <https://www.bipm.org/en/measurement-units/si-prefixes>
- <https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9>

## Compare exact decimal tokens with binary operands. Check how comparison direction, absolute tolerance, quantization and finite scalar rules change the oracle.

- <https://peps.python.org/pep-0485/>
- <https://docs.python.org/3/library/math.html>
- <https://docs.python.org/3/library/fractions.html>
- <https://docs.python.org/3/library/decimal.html>
- <https://docs.python.org/3/tutorial/floatingpoint.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.isclose.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.allclose.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.testing.assert_allclose.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.nextafter.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.spacing.html>
- <https://numpy.org/doc/stable/reference/generated/numpy.finfo.html>
- <https://docs.python.org/3/library/sys.html>

## What survives serialization and a runtime change? Preserve original tokens, units and per-row decisions.

- <https://docs.python.org/3/library/json.html>
- <https://www.rfc-editor.org/rfc/rfc8259.html>
- <https://docs.python.org/3/library/stdtypes.html>
- <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/EPSILON>
- <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_SAFE_INTEGER>
- <https://docs.pytest.org/en/stable/reference/reference.html>
- <https://www.gnu.org/software/gsl/doc/html/math.html>
- <https://www.boost.org/doc/libs/latest/libs/math/doc/html/math_toolkit/float_comparison.html>
- <https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html>
- <https://tc39.es/ecma262/multipage/ecmascript-data-types-and-values.html>
