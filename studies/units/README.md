# Changing the unit flips the winner

[English](https://www.nthpeak.tech/blog/scoring-near-zero#unit-switch) · [中文](https://www.nthpeak.tech/zh/blog/scoring-near-zero#unit-switch) · [25 source notes](reading.md)

A synthetic test for numerical graders. There are no model responses here. We intend exact decimal inputs. The inclusive allowance is the larger of 2 nA and 1% of the absolute reference. Scientific tolerances and sign requirements must be chosen independently for each actual application.

## Interactive notebook and finer probes

[Open the bilingual notebook on GitHub](unit-switch.ipynb) · [Download it](https://github.com/czstudio/nthpeak-evaluation-examples/releases/download/v1.13.0/unit-switch.ipynb) · [Finer sweep](https://github.com/czstudio/nthpeak-evaluation-examples/releases/download/v1.13.0/unit-boundary-sweep.zip)

The notebook, fine.py and fine.csv are supplements to the v1.13.0 source archive and available as separate release assets. Run `python3 fine.py` here to reproduce 48,048 additional probes. Each offset is in steps of the binary64 limit in nA, with the physical offset fixed before conversion. Side −1 moves inward, +1 outward. At half a step outward 241 answers pass in all three units despite exceeding the exact tolerance. These off-grid decimals test a different contract from the integer pA exercise.

## Reproduce

Use ordinary binary64 round-to-nearest Python 3.10+ with assertions enabled. Run in this directory, using the standard library.

```sh
python3 units.py
python3 audit.py
python3 panel.py
python3 repair.py
node check.mjs
```

Node is optional. It independently generates values from integer picoamperes, checks the exact comparisons with bounded integer products and repeats the three binary64 rules for all 6,006 records. Both languages use the same representation. The agreement test establishes reproducibility, not correctness.

## Files

* boundaries.csv has 1,001 references (0 through 1,000 nA), both sides and three offsets. Negative offset moves inward on either side. Each three-character string encodes reference maximum, reference additive and symmetric maximum in that order. Read as text so leading zeroes survive. The exact column uses rational arithmetic. The other three columns parse decimal values directly in each stated unit. uA means µA.
* summary.csv counts rows with at least two different unit decisions and errors against each rule’s own rational result. The grid follows the first rule. own.csv repeats the edge test at each rule’s own endpoints, retaining only values exactly representable in integer pA. The symmetric upper edge has a smaller denominator because its relative branch uses r/99.
* routes.csv compares direct parsing, multiplying parsed values back to nA, allowing the next larger threshold, testing a closed interval, and exact comparisons on the parsed operands with rational 1/100. max_excess_steps measures positive excess in units of math.ulp(limit) using the displayed script. agreement.csv reports every three-unit pattern for the maximum rule on the exact boundary.
* panel.csv encodes the lower then upper candidate, both on the boundary. pairs.csv aggregates their paired decisions. replay.csv rounds each answer to the specified number of decimal places in nA with ties to even before serialization, leaving the reference and tolerance unchanged. A change in answer precision can change the correct answer to the grading question.
* repair.py checks a separate fixed-point contract on this finite decimal grid and rejects off-grid inputs. It is an offline demonstration on bounded data, not a parser for arbitrary untrusted input. The original decimal tokens must survive until the conversion.

The constructed endpoints overrepresent ties by design. None of these proportions estimates a real benchmark failure rate. All formulas are evaluated on finite scalars. The NumPy-style comparison is an implementation of the documented formula, not a survey of NumPy versions.
