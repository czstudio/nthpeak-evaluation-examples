# When padding an 8 Hz tone moves the strongest bin off 8 Hz

[English](https://www.nthpeak.tech/blog/terminal-spectrum#eight-hertz) · [中文](https://www.nthpeak.tech/zh/blog/terminal-spectrum#eight-hertz)

For a real cosine starting at phase zero, 64 samples at 64 Hz, a rectangular window and no detrending, the positive interior bin with the largest magnitude moves from 8 Hz (64-point DFT) to 8.015625 Hz (8,192 points). Both transforms have a bin exactly at 8 Hz. This is a deterministic comparison of estimators. No agent, sensor or stochastic noise model was evaluated.

## Replay

In a copy run `python3 -B run.py`, `python3 -B score.py`, then `python3 -B fit.py`. Python 3.10+ standard library. Optional independent check with NumPy: `python3 -B numpy_check.py`. We used NumPy 2.0.2 to recreate all inputs directly and compare all 30,240 winning bins using fft, then orthonormalize the 4,095 candidate sine/cosine pairs with QR to check the 480 least-squares winners.

- Sampling rate 64 Hz. Real unit cosine or positive complex exponential at base frequencies 1, 2, 4, 8, 12 Hz plus 0, .02, .07, .17, .31, .47 Hz. Initial phase jπ/16 for j from 0 to 15. A phase shift of π negates a real signal, preserving magnitude. Complex phases are redundant for this metric. This synthetic grid deliberately emphasizes low frequencies and a tight threshold. No random sampling.
- Use the first 64, 128 or 256 samples, with time starting at zero. Modes real and complex use rectangular windows. Mode hann applies the periodic Hann, (1−cos(2πi/L))/2, to L real observations **before** appending zeros. No detrending, DC removal or taper of the padded region. The complex control is generated separately, not recovered from the real signal.
- peaks.csv records the maximum over strictly positive frequencies below 32 Hz at all powers of two from the record length through 8192. run.py samples nested grids from the longest transform, combining conjugate components for real cosines. The smaller bin wins ties. No near tie within 1e-9 absolute magnitude was observed. Report k×64/N Hz. In scores.csv pass_001 means absolute error ≤0.01 Hz against the generating frequency, not against the peak location. changes.csv compares N to 2N on exactly the same record. MAE and maximum error are in Hz. Group integer means integer Hz, regardless of record duration.
- fit.csv compares magnitude and sinusoidal least squares on the same 4,095 frequencies for one second of real data. Fit both quadratures without intercept at each frequency. For design X and data x, maximize (Xᵀx)ᵀ(XᵀX)⁻¹(Xᵀx). fit.py uses double-angle identities for XᵀX and DFT values for the two correlations. trace.csv shows direct sums near the zero-phase 8 Hz peak, including cosine and sine energies cc, ss, their cross product cs, and absolute residual energy (zero to displayed precision at 8 Hz). No interpolation between candidates.
- Controls and thresholds are exploratory. Frequencies recur and multiple rows reuse almost identical signals. Fractions summarize these cases, not independent trials or performance guarantees. The QR check is for this grid only. A fit using the same sinusoidal family as the generator is a deliberately favorable control.

Background: [NumPy FFT conventions](https://numpy.org/doc/stable/reference/routines.fft.html), [SciPy spectral analysis](https://docs.scipy.org/doc/scipy/tutorial/signal.html#spectral-analysis), [Smith on zero padding](https://www.dsprelated.com/freebooks/mdft/Zero_Padding_Theorem_Spectral.html).

## Follow-up: an offset of 0.1

Run `python3 -B offset.py` after the primary calculations. Add 0.1 to all 64 real values. offset.csv compares fitting two quadratures as before, first centering just the observations, and fitting an intercept by centering both observations and basis columns. All use the same 4,095 frequencies and 0.01 Hz acceptance rule. The counts are 327, 429 and 480 out of 480. numpy_check.py also checks these 1,440 choices by QR. This is an exactly constant shift in the generator, not a time-varying drift or a noise experiment. Measurements are synthetic and unitless.

## Follow-up: separating grid error from peak displacement

Run `python3 -B continuous.py` to produce continuous.csv for one-second real rectangular records. Bracket each 8,192-point winner by its two neighboring grid frequencies. Check that the derivative of the squared DTFT magnitude is positive at the left and negative at the right. Bisect its sign for 48 iterations using the direct 64 samples. Check the refined magnitude against the grid magnitude with the finite geometric sum. Columns give the local stationary point, its difference from truth and the grid winner minus that point, rounded to six decimals. Grade before rounding. This is numerical local refinement, not a certified global optimum. numpy_check.py checks against the best positive interior bin on a separate 65,536-point grid. This diagnostic was added following Claude's static review.
