# Two clean templates and a $6,000 quote

[English](https://www.nthpeak.tech/blog/build-or-buy-evaluation-data#clean-pilot) · [中文](https://www.nthpeak.tech/zh/blog/build-or-buy-evaluation-data#clean-pilot)

A synthetic procurement example. These are assumptions, not supplier prices, observed defect rates or customer records. A fixed internal build costs $10,000. Buying costs $6,000 plus $800 integration and $2,000 initial review. For each affected template we budget 90 minutes of shared diagnosis plus 36 minutes for each of ten rechecks, at $80/hour. This is $600 per affected template. All 100 tasks are eventually accepted. The supplier fee already covers its own repairs. A tie is not an overrun.

## Run offline

In this directory use Python 3.10+ with assertions enabled. Run `python3 -B bounds.py`, `python3 -B decision.py`, `python3 -B sequential.py`, `python3 -B alternatives.py`, `python3 -B audit.py`. Python standard library only. The CSVs use exact fractions. Parse them as text with fractions.Fraction rather than letting a spreadsheet interpret them as dates.

## Assumptions and identification

Each batch has ten templates. All ten tasks in an affected template need rechecking. Conditional on K affected templates their identities are a uniform subset. Each template is affected with probability 1/5 and each distinct pair is jointly affected with probability 1/25. Thus E[K]=2 and E[K(K−1)]=18/5. This is pairwise independence of templates, not mutual independence and not independence of tasks.

laws.csv gives the 23 distinct extreme distributions and a binomial reference. The three equality rows are 1, k and k². Four positive coordinates would have a nonzero direction preserving the three constraints, so the point could move both ways without leaving the simplex. Enumerating triples and allowing zero weights covers all vertices. With a uniform draw of r distinct templates, the chance of a clean pilot conditional on K=k is choose(10-k,r)/choose(10,r). We exclude distributions for which the observation has zero probability. A mixture's conditional risk is a weighted average of its constituents' risks, with weights proportional to prior mixture weights times event probabilities. Thus vertex minima and maxima in bounds.csv are sharp, including for fractional objectives. Independent means ten mutually independent template indicators.

Before inspection, k(k−2) ≤ 80 I(k≥3) and k(k−1) ≥ 6 I(k≥3) give 2% to 60%. A (V14) has masses 8%, 90%, 2% on 0,2,10. B (V21) has masses 20%, 20%, 60% on 0,1,3. Both give 64% probability of two clean templates. A then has zero overrun risk, B has 43.75%. For k≥3 a clean pair is at most 7/15 likely, so 60% × (7/15) / 64% proves the upper bound. All pilot probabilities concern the same lot, screened without replacement, not a future draw.

## Files

- pilots.csv holds exact negative-screen probabilities and conditional risks, conditional mean K and expected positive part of K−2. Multiply the last by $600 for expected dollars over budget including zero excess on non-overruns. bounds.csv varies the largest affordable K from 1 to 5.
- decision.csv compares 11 fixed policies. Pay for r extra diagnostic checks regardless of their findings. Buy only if all are clean, otherwise build at $10,000. Extra cost per check is separate from the routine review and buys distinct work. Positive gain means expected savings versus building immediately. A late_loss of $300 or $600 models one additional fixed consequence when K exceeds two and the buyer proceeds. It does not include diagnostic charges in that trigger. No stopping early, refunds, negotiation, capacity constraints or supplier selection. The min_gain and max_gain may come from different laws at each r.
- stress.csv keeps specificity at 100%. An affected template is detected independently with the indicated sensitivity. Both the batch and pilot are otherwise unchanged.
- audit.py enumerates all 1,024 assignments for each archived law and checks the probability and policy calculations with a fixed order of probes, equivalent by symmetry. It does not estimate a distribution from data.

See [NIST on lot sampling](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc21.htm) and [FAR 15.407-2 on make-or-buy decisions](https://www.acquisition.gov/far/15.407-2) for background only. Neither supplies the numerical assumptions.

Run `python3 -B sequential.py` before audit.py for the early-stop alternative in early.csv. Cap r at 0 through 10, terminate at the first defect, pay $20 for each check actually made, and omit the extra delay loss. The purchase branch is unchanged. Expected checks equal the sum of the probabilities that the first j checks were clean for j=0 through r−1. The audit simulates the stop rule on each binary assignment, exhaustively.

## Alternative assumptions after review

Run `python3 -B alternatives.py` for alternatives.csv. The common-shock case draws ten independent indicators with probability 0.9 and copies one Bernoulli(0.2) indicator across all ten otherwise. Each marginal stays at 20% but a pair now fails jointly with probability 5.6%. In the curated design a supplier able to choose r sound templates always presents those first. It passes exactly when K ≤ 10−r. In the sensitivity80 design take a random pilot with independent 80% detection of affected templates and no false alarms. Each alternative includes the $20 extra cost per check, no early stopping, and no late penalty. These are structural stress tests with no assertion about real suppliers.
