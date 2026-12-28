# When rounding flips a chart answer

Nth Peak · [Article](https://www.nthpeak.tech/blog/chart-legend-leakage#rounding) · [中文](https://www.nthpeak.tech/zh/blog/chart-legend-leakage#rounding)

[Read the bilingual notebook](rounding.ipynb) · [Open in Colab](https://colab.research.google.com/github/czstudio/nthpeak-evaluation-examples/blob/main/studies/precision/rounding.ipynb). Includes the 217-row snapshot and uses only the Python standard library.

**Question 21019.** Which series had the larger change from 2000 to 2023, using only the four printed endpoints? A, B or equal? [Plain](21019-plain.svg) · [Annotated](21019-annotated.svg). A different prompt asks which series gained more in the original data. The display alone may leave this undecidable. No people or models were scored.

Run on Python 3.10+ with only the standard library. Work in a copy if you want to preserve all originals.

- Run `python3 analyze.py` to regenerate summary.csv, reversals.csv and transition.csv. Start with values.csv. Rows are 217 World Bank economies with non-aggregate region codes and all four endpoints. We enumerate unordered pairs. The 23,436 comparisons share economies. They are not independent draws.
- Run `python3 audit.py` to check the main window with scaled integers and rebuild audit.csv, questions.csv and key.csv. The question file holds all one-decimal endpoints. Keep the key file and row IDs out of model inputs. The alphabetical order is for verification only. For evaluation, randomize A/B, remap answers and isolate all uses of a source series by splitting economies before forming pairs. Treat this public bank as development material.
- Run `python3 render.py 21019` to generate two SVG number panels in your working directory. Replace the number with any ID in questions.csv. Render the SVGs to pixels if evaluating image-only input. The panels contain only numbers, with no geometry that could encode extra precision. In the annotated panel, changes are calculated before rounding. Preserve full accessible alternatives for readers.
- The source change is final minus initial. The raw gap subtracts B's change from A's. The display gap rounds four endpoints before differencing. The legend gap rounds each source change once. A strict flip requires opposite nonzero signs. Source ties are classified first. Shown ties in summary.csv exclude source ties. The audit counts conflicts between two display methods including ties separately. Safe means the absolute displayed gap is at least two display units under round-to-nearest with half away from zero on positive endpoints. Half-even is a separate sensitivity calculation. The certificate does not cover measurement uncertainty.

## Provenance

World Bank, World Development Indicators, [Life expectancy at birth, total (years), SP.DYN.LE00.IN](https://data.worldbank.org/indicator/SP.DYN.LE00.IN), API update 2026-12-16. Sources include UN World Population Prospects and national statistical offices. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Nth Peak filtered the data to four years, paired economies, rounded values and created synthetic displays and checks. No endorsement implied. Figures are estimates and may be revised.

The archived values.csv is the reproducible input. To refresh, save the [observations](https://api.worldbank.org/v2/country/all/indicator/SP.DYN.LE00.IN?date=2000:2023&format=json&per_page=10000), [economies](https://api.worldbank.org/v2/country?format=json&per_page=400) and [series metadata](https://api.worldbank.org/v2/sources/2/series/SP.DYN.LE00.IN/metadata?format=json) as life.json, members.json and metadata.json, respectively. Run `python3 extract.py DIRECTORY` and repeat the steps above. A newer API snapshot can yield different values.

We also queried the same API snapshot with one request per year. For each year Y in 2000, 2010, 2019 and 2023, save https://api.worldbank.org/v2/country/all/indicator/SP.DYN.LE00.IN?source=2&date=Y&format=json&per_page=400 as year-Y.json. Run `python3 check_years.py DIRECTORY` to compare 868 decimals to values.csv. This checks retrieval and extraction against the same source vintage, not the validity of the estimates. The half-even comparison in audit.csv does not use the half-up certificate.
