# Both say 60.24%. One answered one more question correctly.

Nth Peak · [English](https://www.nthpeak.tech/blog/whose-average#one-question) · [中文](https://www.nthpeak.tech/zh/blog/whose-average#one-question)

This is a reanalysis of [M-A-P Team et al., SuperGPQA, arXiv:2502.14739v4](https://arxiv.org/abs/2502.14739v4) (28 March 2025, [CC0](https://creativecommons.org/publicdomain/zero/1.0/)). The published tables are historical. No models were queried and no item predictions were available to this analysis. Dates in model names refer to the paper. We use the hierarchy in the paper’s methods, with 13 disciplines, 72 fields and 285 subfields.

## Reproduce offline

Python 3.10+ and its standard library are sufficient for the following commands. Work on a copy to keep previous outputs.

1. Run `python3 analyze.py` on scores.csv. It enumerates every integer score consistent with each of 21,375 two-decimal percentages, assuming ordinary rounding to nearest and one binary score per question. We include both half-step boundaries and require a unique solution. It writes ranks.csv, pairs.csv, focus.csv and path.csv. Order is determined with rational arithmetic. Displayed decimals in derived files are rounded only for reporting.
2. Run `python3 transfer.py` to reproduce transfer.csv and two.csv. Run `python3 bands.py` for cumulative gap bands. These windows and examples were chosen after looking at results. They describe this file, not independent samples.
3. In focus.csv a positive gap favors o1-2024-12-17 over DeepSeek-R1-Zero. The two have 15,981 and 15,980 correct answers. Subfield weights start at n/26,529. In path.csv, per_mille_equal = 10 moves 1% of the way to an equal-subfield allocation by linear interpolation. This parameter is not total variation distance.
4. In transfer.csv one unit means 1/26,529 of total weight. Subfield rates are held fixed and one donor and one recipient selected. Each of the 80,940 ordered directions is counted once at each budget. The worst remaining gap is expressed in correct-answer equivalents. These are fractional reweightings, not changes to specific responses or estimates of traffic. In two.csv each listed direction removes or reverses the original lead.
5. In pairs.csv, a minus b determines each gap. Equal means a simple average across 285 subfield rates, with no intermediate field or discipline average. A disagreement means different correctness, not different answer strings. For n questions with x and y hits the minimum and maximum discordant counts are |x−y| and min(x+y,2n−x−y). Sum the bounds across subfields. A pooled tie at the displayed precision may conceal a strict order.

## Audit against the original PDF

Download [v4](https://arxiv.org/pdf/2502.14739v4). Use PyMuPDF for extraction and Poppler for the second reading. Commands from this folder:

```sh
python3 extract.py super.pdf
python3 analyze.py
python3 transfer.py
python3 bands.py
pdftotext -layout super.pdf paper.txt
python3 audit.py paper.txt
```

Table 10, pages 64–65, gives the counts. Tables 15–89, pages 100–249, give percentages in scores.csv, in the paper’s caption order. The extraction uses column positions specific to this PDF. The audit separately reads the numbers from Poppler’s text layout and checks both pooled and equal-subfield percentages for all 75 entries against Table 12 on page 79. We reconcile one spelling variation, Yi-Lighting in the appendix and Yi-Lightning in Table 12. These checks do not validate the authors’ answer keys or reconstruct individual responses.

The archive includes zero-shot reasoning and chat models and five-shot base models. The focal comparison uses two reasoning entries with the same reported zero-shot protocol. The 75-entry screen describes the aggregation rule across published rows. It cannot establish a fair comparison of deployment systems or of current model capabilities.

## Close-pair control

Run `python3 near.py` for all 11 pairs within 0.1 percentage point on the exact pooled score. The cutoff is descriptive and was chosen after seeing results. For each leading model, sorted subfield differences and binary search count all single-donor transfers that strictly reverse its lead. The tie column divides the lead by the largest spread in subfield rates, without limiting donor capacity. Values beyond a donor's size are only lower bounds. All enumerated budgets up to 50 are feasible for every donor. Only the one-question comparison can be reversed with two units. Five of the eleven reverse under equal subfield weighting.
