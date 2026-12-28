# Evidence notes

These are methodological references, not data from the cited benchmarks. All measurements use the Nth Peak synthetic plate.

1. [15. Floating-Point Arithmetic: Issues and Limitations](https://docs.python.org/3/tutorial/floatingpoint.html) — Decimal fractions generally have no finite base-two representation. Printed dimensions can hide that difference.
2. [decimal](https://docs.python.org/3/library/decimal.html) — Construct Decimal from a string to preserve the decimal token.
3. [math](https://docs.python.org/3/library/math.html) — A nonzero relative tolerance can inadvertently enlarge a fixed width band.
4. [PEP 485 – A Function for testing approximate equality | peps.python.org](https://peps.python.org/pep-0485/) — Absolute and relative error criteria answer different questions. Our contract specifies a fixed absolute band.
5. [Built-in functions](https://docs.python.org/3/library/functions.html) — Rounding a float for display does not recover the original token.
6. [fractions](https://docs.python.org/3/library/fractions.html) — A Fraction constructed from a string is the second reader’s independent representation.
7. [numpy.isclose](https://numpy.org/doc/stable/reference/generated/numpy.isclose.html) — The reference value matters in a relative closeness test. We do not adopt the defaults.
8. [numpy.round](https://numpy.org/doc/stable/reference/generated/numpy.round.html) — Scaling and rounding arrays can incur additional representation error.
9. [numpy.finfo](https://numpy.org/doc/stable/reference/generated/numpy.finfo.html) — Machine epsilon measures a local gap around one. It is not a manufacturing tolerance.
10. [Number.EPSILON - JavaScript | MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/EPSILON) — An absolute epsilon calibrated at one has no implicit engineering scale.
11. [What Every Computer Scientist Should Know About Floating-Point Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) — Rounding and cancellation explain why inspecting the computed residual is useful here.
12. [BigDecimal (Java SE 21 & JDK 21)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/math/BigDecimal.html) — A decimal object built from a binary double can preserve the wrong input exactly. This issue also arises outside Python.
13. [API Reference - pytest documentation](https://docs.pytest.org/en/stable/reference/reference.html) — Testing approximate equality requires explicit tolerances.
14. [Strategies Reference - Hypothesis 6.183.0 documentation](https://hypothesis.readthedocs.io/en/latest/reference/strategies.html) — Include endpoint examples deliberately. A continuous generator need not visit them.
15. [Circle](https://ezdxf.readthedocs.io/en/stable/dxfentities/circle.html) — The stored quantity is the radius. The contract specifies diameter.
16. [LWPolyline](https://ezdxf.readthedocs.io/en/stable/dxfentities/lwpolyline.html) — A closed rectangle is a special case of a lightweight polyline. Other shapes need different geometry.
17. [Object Coordinate System (OCS)](https://ezdxf.readthedocs.io/en/stable/concepts/ocs.html) — We restrict the drawings to the default plane.
18. [HEADER Section](https://ezdxf.readthedocs.io/en/stable/dxfinternals/sections/header_section.html) — The test uses a fixed millimetre header.
19. [shapely.distance](https://shapely.readthedocs.io/en/stable/reference/shapely.distance.html) — Clearance from a point to a rectangular cutout involves the nearest point on the rectangle.
20. [shapely.set_precision](https://shapely.readthedocs.io/en/stable/reference/shapely.set_precision.html) — A precision grid can change the measured geometry. The revised comparator uses unrounded hole coordinates.
21. [itertools](https://docs.python.org/3/library/itertools.html) — The larger spacing sweep uses separability to count triples. The primary grid actually reads every generated file.
