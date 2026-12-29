# A full tour of eight equal rewards hides every equal-count substitution in the final balance

[English](https://www.nthpeak.tech/blog/save-game-regression#last-chest) · [中文](https://www.nthpeak.tech/zh/blog/save-game-regression#last-chest) · [Sources](reading.md)

This is an original synthetic Python state machine. No engine, player telemetry or trained agent is involved. With CPython 3.10+ and assertions enabled, run in this directory in order. Generated CSVs are overwritten.

```sh
python3 replay.py
python3 check.py
python3 fresh.py
python3 schedule.py
python3 robust.py
python3 mix.py
python3 minimax.py
python3 weights.py
```

The initial wallet is 28. Each chest pays seven once. Load four claimed flags on eight chests. Bit 0 identifies A. Every different ordered pair of four-claim masks is one case, equally weighted. Traces are differences in coins after opening A to H. The first unequal wallet is one-based. Repeated claims never pay. The final wallet is 56 for all 4,830 wrong pairs, including both disjoint and almost identical sets. This is a conditional result about substitutions, not about arbitrary save bugs.

- readout.csv counts prefix subsets for a specified pair with r substitutions under a uniformly random visit order. final_hits counts a discrepancy at that visit alone. step_hits keeps any earlier discrepancy. check.py enumerates all 40,320 permutations for one representative per distance and checks every prefix. Symmetry by relabeling makes these representatives sufficient.
- restart.csv replays four specific payloads across four orders in 16 separate interpreter launches. The lost-all and lock-all controls change the total number claimed. The exhaustive sweep uses new JSON objects in one process.
- schedules.csv scores every nonempty choice of observation times for the fixed A–H walk. A hit means any sampled balance differs. frontier.csv gives the lexicographically first maximizer and number of ties. require_final forces the last read to include H. Uniform pairs give the greatest weight to two substitutions.
- stress.csv changes the weights of rewards or the support of errors. The starting wallet is held equal for each pair. With unequal rewards this isolates future payments and may not correspond to earnings from past visits. adjacent swaps only neighboring flags. lost_one clears a single flag. block_exchange complements every flag. The end and at_2_5 columns are fixed benchmarks at all budgets.

中文。看 traces.csv 时，A 到 H 是每次开箱后异常余额减正确余额。两次读数的推荐位置只适用于等额奖励、固定路线和等权替换。脚本不会改动任何真实存档。

mixture.csv partitions the deletion fraction into intervals where the best pair of readings stays constant. Both families are uniform internally. Neighboring policies tie at a shared endpoint. At p=0 any of the three best pure substitution schedules is optimal. At p=1 any pair ending at eight is optimal. Read the listed schedules on interval interiors.

regret.csv reports the largest gap from the same-budget optimum across 16 scenarios. The independent set simulation checks end, at_2_5 and best against stress.csv. It also enumerates all 255 choices. Its worst_gap column is an exact fraction of the scenarios’ respective case counts, never an estimate of player risk.

weighting.csv gives two-read policies on open intervals for mixtures of two substitution distances. The weight is the probability of the second distance, uniform over pairs within each distance. Ties at interior boundaries include both adjacent winners.

[Open the bilingual notebook](https://github.com/czstudio/nthpeak-evaluation-examples/blob/v1.20.0/studies/claims/save-replay.ipynb) to reproduce both examples with five standard-library cells, offline or in Jupyter.
