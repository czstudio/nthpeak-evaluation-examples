# A scientific computing task for terminal agents

Give an agent [task.md](task.md) in an empty working directory. Keep the grader outside that directory. The answer is public, so this is a calibration exercise. Exclude it from private accuracy estimates.

The measurements are 2, 4 and 6 milliseconds. A program using the sample standard deviation returns 2 ms. It can run perfectly and fail the question. The three observations constitute the entire population, so the required divisor is three.

## Try two outputs

From the repository root, using Python 3.10 or newer and a fresh directory for the output files, run the following commands. No model, third-party packages or network required.

```sh
tmp=$(mktemp -d)
printf '%s\n' '{"sd_ms":1.632993}' > "$tmp/population.json"
printf '%s\n' '{"sd_ms":2}' > "$tmp/sample.json"
python3 science/grade.py "$tmp/population.json"
python3 science/grade.py "$tmp/sample.json"
```

The first command that runs the grader returns exit code 0 and reason `pass`. The second intentionally returns 1 and `outside_tolerance`. For an actual submission replace the argument with the path to the result file. Only use a regular file copied out of your execution environment. This tool reads a file and never executes the submitted program. The surrounding harness must enforce runtime limits and record timeouts separately.

## How close is close enough?

The reference is √(8/3) ms. The inclusive tolerance is 0.001 ms. Rounding the reference to 1.633 before comparison would reject 1.63199317, which is inside the true interval. The checker compares rational squares so that this boundary does not depend on a rounded floating-point reference. Numbers written as strings, duplicate keys, nonfinite values and extra fields fail separately.

```sh
python3 -B science/test_grade.py
python3 -B science/replay.py
```

The tests cover 20 checks including points on both sides of both boundaries, units, format errors and file handling. The replay also runs five separate [near-zero current controls](near-zero-tests.csv). Those use a different acceptance rule. See [near-zero scoring](https://www.nthpeak.tech/blog/scoring-near-zero) for the difference between an additive tolerance and a maximum, and [the replay protocol](https://www.nthpeak.tech/blog/scientific-replay-record) for what to retain when a result changes.

For a second experiment, [recompute a frequency from its Fourier bin](https://www.nthpeak.tech/blog/terminal-spectrum). A mistaken index passes nine of twenty-four cases. The [program](../experiments/spectrum.py) and [all outcomes](../experiments/spectrum.csv) are included.

Cite nthpeak, *A scientific computing task for terminal agents*, with the commit you tested and any changes to the scoring contract. The runnable output grader was added after v1.3.0. [Scientific computing environments](https://www.nthpeak.tech/rl-environments/scientific-computing) describes the broader task design.
