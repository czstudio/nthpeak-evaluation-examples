# How often does a bad verifier create a mixed reward group?

Run `python3 controls.py` with Python 3.10 or later. No model or external data required.

For eight independent attempts at 1% success, a perfect grader returns a mix of passes and failures 7.73% of the time. Accepting each wrong answer independently with probability 2% raises that frequency to 21.50%. In 64.06% of the recorded mixed groups all answers are wrong. If instead 2% of prompts accept every answer and the rest are graded perfectly, the mixed rate falls to 7.57%. True positives always pass. Prompt difficulty is constant. These figures describe an analytical example, not measured training gains.

The same file includes two independent worked examples. One compares hypothetical rental and maintenance prices. The other enumerates all 27 three-event traces in the [retry exercise](../../coding) and computes the probability of exposing the last-key defect with independent uniform sampling. Adjacent-only retries never expose it.

Read the [verifier derivation](https://www.nthpeak.tech/blog/rlvr-verifier-errors), [cost assumptions](https://www.nthpeak.tech/blog/rl-environment-cost) and [retry sampling analysis](https://www.nthpeak.tech/blog/synthetic-data-expert-review).
