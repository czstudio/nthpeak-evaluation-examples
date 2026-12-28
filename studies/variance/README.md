# A correct standard deviation after losing a row distinction

[Article](https://www.nthpeak.tech/blog/scientific-replay-record#lost-bit) · [中文](https://www.nthpeak.tech/zh/blog/scientific-replay-record#lost-bit)

Run `python3 -B run.py` then `python3 -B verify.py` in this directory with assertions enabled. Standard library, CPython 3.10+ with nearest-even binary64. The archived results are for the arithmetic in run.py. Operation order, extended precision and different reductions can change outputs. This is an exploratory numerical stress test with synthetic integer inputs. No AI systems or named libraries were ranked.

## Try to distinguish the two columns

Read twins.csv as text or arbitrary-precision integers. With C = 2^53, A adds (0,1,2,4,8), B adds (0,0,2,4,8). Population variances are 8 and 8.96. The two arrays encode to identical binary64 words, row for row. The accepted population standard deviations have disjoint intervals at absolute tolerance 0.001 and zero relative tolerance. Anyone who only receives those words and the same task instruction cannot reliably answer both. No row is dropped. The first two values in A become indistinguishable.

For A, examine cases.csv at offset 9007199254740992 in order 0 2 4 1 8. The online recurrence returns variance 8 exactly. Replacing the 1 by a second 0 gives B in corresponding order, with the very same online result. Subtracting an integer anchor before conversion preserves both answers in this example.

## Files

- run.py shifts (0,1,2,4,8) by zero and each power of two from 2^0 through 2^56. All 120 permutations per offset. cases.csv gives the residual order and five **variances**, before square root. No recentering in raw (mean of rounded squares minus squared mean), two_pass (mean, then squared residuals) or online (Welford update). shift_float subtracts the first reading after conversion, shift_int subtracts in integer arithmetic before conversion. Both then call the same two-pass function. Sums in the batch methods use math.fsum. These are five implementations, not five information-equivalent inputs.
- summary.csv counts accepted **standard deviations** against two references. pass_original uses the exact integer source, pass_stored uses integers recovered from rounded doubles. Only pass_original answers the original question. Both tests include the endpoints of an absolute tolerance of 0.001. Negative variances are invalid and fail. Distinct counts stored input values. Unique outputs counts distinct variance values. Rows are exhaustive for this grid, not independent samples. The grid does not locate universal failure thresholds.
- verify.py rechecks both targets by pairwise squared differences with integer arithmetic, evaluates square roots at 70 decimal digits, checks every summary group, and writes twins.csv from integer rows. It checks the grading of the saved outputs, not an independent implementation of all five algorithms. The integer identity in run.py has an exact numerator and denominator, followed by floating division. The check avoids that final division in binary64.
- In this grid at 2^53 the online method passes 12 of 120 orders against the source and none against the stored target. Those 12 include duplicate encoded sequences because two residuals coincide. Do not use the count as a production error rate. At 2^56 all five stored inputs coincide. At 2^28 the raw variance is zero with all inputs still distinct.

Numerical background: [Goldberg on cancellation](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html), [Cook on variance algorithms](https://www.johndcook.com/blog/2008/09/26/comparing-three-methods-of-computing-standard-deviation/), [RFC 8259 §6](https://www.rfc-editor.org/rfc/rfc8259#section-6).

## Follow-up controls

Run `python3 -B controls.py` for origins.csv and controls.csv. These additions followed static review by Claude. For stored offsets (0,0,2,4,8) at 2^53, enumerate integer originals in row order under nearest-even rounding. Neighboring binary64 values are at most two apart locally, so searching ±2 per reading covers every integer preimage. There are 36 ordered originals and 24 distinct population variances. At tolerance 0.001 their distinct standard deviation intervals are disjoint. At most three originals share any accepted answer, without column identifiers, source metadata or side information. This is a counting bound, not an empirical probability. The second file varies the origin by two, the final residual and the tolerance. No controls were held out. All offsets and original inputs in the CSVs should be parsed as integers, never via floats.
