# When the retrieval budget changes the winner

[English](https://www.nthpeak.tech/blog/long-context-retrieval-evidence#one-more-page) · [中文](https://www.nthpeak.tech/zh/blog/long-context-retrieval-evidence#one-more-page)

On 7,345 HotpotQA distractor development questions with ten paragraphs each, the weighted rule keeps both annotated titles on 1,522 questions at k=2 versus 1,217 for title overlap. At k=8, the counts are 5,325 and 5,489. The ordering also flips under uniform random tie breaking in expectation. This exploratory diagnostic measures pair coverage conditional on a supplied pool. No answer, generator or long-window model is scored.

## Replay

Run `python3 -B score.py` and `python3 -B audit.py` in this directory using Python 3.10+ with assertions enabled. To rebuild ranks.csv first, run `python3 -B extract.py /path/to/hotpot_dev_distractor_v1.json` using the [pinned mirror](https://raw.githubusercontent.com/hydraxman/HotpotQAPlayer/5da2c27dc8ff1feec37454bbde129e838f165ae4/hotpot_dev_distractor_v1.json). The upstream download was unavailable for independent byte comparison. Exclude 60 shorter pools from 7,405. Keep 5ae61bfd5542992663a4f261 because both titles exist despite an invalid supporting sentence index. Its second marked ranks are 8, 6 and 7 for all, title and weighted.

Tokenize lowercase ASCII runs [a-z0-9]+, keep stop words, count unique question tokens shared with the title (T) or title plus paragraph (A). The rules are T, A, and A + 2T. Higher wins. Preserve input order for equal scores. Scores do not depend on the subset. Each question has two distinct marked titles, identified from supporting facts only for scoring outcomes.

- ranks.csv records one-based marked positions, the best and worst possible later rank over tie orders, its rank under reversed input order for ties, and number of marks tied at the lower marked score. The two extrema use labels and are diagnostic only.
- histogram.csv counts B, the number of unmarked paragraphs preceding the later mark. curves.csv counts successes across every size-d subset of eight distractors, always retaining both marks in the pool. For each question sum C(B,j) C(8-B,d-j) over feasible j ≤ k−2. Divide by C(8,d) and average questions. audit.py checks the combinatorics by enumerating 256 masks at each of nine B values, reusing archived ranks. This does not check tokenization.
- ties.csv reports full-pool pair counts and forward individual title hits out of 2n. uniform.csv averages over uniform orders within each tied score block analytically. With g marked items in the cutoff block of m, and s places left clipped to [0,m], all g fit with probability C(s,g)/C(m,g). paired.csv compares weighted and title rules under forward ties question by question. “both” in kind pools the two question types.
[HotpotQA](https://hotpotqa.github.io/), Zhilin Yang et al., [EMNLP 2018](https://aclanthology.org/D18-1259/), distractor development v1, based on Wikipedia contributors' work. Source data and derived CSVs here are [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Nth Peak omitted paragraph text, converted supporting annotations to title ranks and computed subset and tie diagnostics. No endorsement implied.

Run `python3 -B contrast.py` to partition paired results. “Fixed” means neither rule can change its binary result at this cutoff under any tie break. Ambiguous rows can have one or two unstable results. This stratum changes with k. Net is weighted wins minus title wins using forward ties. These are descriptive results on the same questions, not independent replications.

## Stronger controls

Rebuild variants.csv using `python3 -B alternatives.py /path/to/hotpot_dev_distractor_v1.json`. A second implementation counts unmarked outrankers and asserts agreement on all three forward later ranks. It also scores A + λT for λ in 0,1,2,4,8,32 and BM25 on the ten title-plus-text passages per question. IDF = ln(11/(df+0.5)), k1 = 1.2, b = 0.75, one term per distinct question token. Document frequency and average token count use all ten candidates. No subset results for BM25. Use CPython 3.14 for closest floating point replay. Run `python3 -B sensitivity.py` on archived ranks to regenerate sensitivity.csv. Standard errors use the sample SD of paired differences divided by √n, in percentage points. They assume independent questions, ignore shared articles and multiple comparisons and are not confirmatory. No tuning or claims on held-out data. Uniform random selection covers both titles with probability k(k−1)/90.

[Reading notes](reading.md) · [Data terms](https://creativecommons.org/licenses/by-sa/4.0/). The CSVs, including variants and sensitivity, have the same attribution and license above.
