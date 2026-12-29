# Why 12 tasks can cover more ground than 100

[Draw and score a stratified audit sample](sample/) · [中文指南](sample/README.zh.md)

A sampling note from [Nth Peak](https://www.nthpeak.tech/blog/ai-data-provider-pilot) for engineers comparing AI evaluation data providers.

Try an experiment before looking at a single model score. Draw 100 distinct issues uniformly from the 500 in SWE-bench Verified. How often will you get something from all twelve repositories?

**About once in twenty draws.** The expected number of repositories is 10.26. The chance of seeing all twelve is just 5.12%. A smaller, deliberately balanced demonstration can cover all twelve every time.

[Open the editable notebook in Google Colab](https://colab.research.google.com/github/czstudio/nthpeak-evaluation-examples/blob/v1.4.0/studies/pilot/coverage.ipynb) or run this from the repository root with Python 3.8 or later.

```sh
python3 studies/pilot/coverage.py
```

Compare stdout with [coverage.csv](coverage.csv). The script reads only the first two columns of [by-repo.csv](../swebench/by-repo.csv). See the [source revision and replay instructions](../swebench/README.md). The notebook embeds those twelve counts so it can run offline.

## One line of the calculation

Of the 500 issues, two are from Seaborn. A draw of 100 misses both with probability C(498,100) / C(500,100), about 64%. Flask has just one issue. The chance of including Flask is exactly 20%.

Multiplying the individual inclusion probabilities would assume independence. Instead, subtract the probability of missing each repository, add back the probability of missing each pair, and continue through all 4,096 subsets. This gives an exact answer before rounding. The implementation grows exponentially in the number of groups. Keep it to small group counts.

## Change the question

Try replacing the twelve counts with eleven 42s and one 38. Same total, same number of repositories. What changed in the probability of full coverage?

For a pilot, use a forced example per required group to check compatibility. Keep a separate random draw to estimate the share of usable tasks. A single example in a group cannot establish its reliability. Repository coverage also says nothing about which bugs a task tests. No commercial provider was scored.
