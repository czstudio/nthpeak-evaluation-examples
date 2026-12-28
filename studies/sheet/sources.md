# Reading notes and design decisions

These sources motivate the protocol or identify its limits. All panel counts come from readings.csv. The first ten pages describe one library and are not independent empirical studies.

- [openpyxl.readthedocs.io · tutorial.html](https://openpyxl.readthedocs.io/en/stable/tutorial.html) — Open formula and value views separately. data_only selects the stored result.
- [openpyxl.readthedocs.io · simple_formulae.html](https://openpyxl.readthedocs.io/en/stable/simple_formulae.html) — openpyxl does not evaluate formulas. Use a calculation engine.
- [openpyxl.readthedocs.io · formula.html](https://openpyxl.readthedocs.io/en/stable/formula.html) — Tokenization can identify operands but cannot establish equivalent behavior.
- [openpyxl.readthedocs.io · validation.html](https://openpyxl.readthedocs.io/en/stable/validation.html) — Validation objects are not enforced by openpyxl. Decide which inputs are admissible before testing.
- [openpyxl.readthedocs.io · defined_names.html](https://openpyxl.readthedocs.io/en/stable/defined_names.html) — Defined names can be local or global. Address-only comparisons omit these bindings.
- [openpyxl.readthedocs.io · openpyxl.workbook.properties.html](https://openpyxl.readthedocs.io/en/stable/api/openpyxl.workbook.properties.html) — Calculation mode and fullCalcOnLoad are separate workbook properties. They are not evidence of evaluation.
- [openpyxl.readthedocs.io · openpyxl.reader.excel.html](https://openpyxl.readthedocs.io/en/stable/api/openpyxl.reader.excel.html) — Keep link handling and data_only explicit in a production reader. No external data source is needed here.
- [openpyxl.readthedocs.io · styles.html](https://openpyxl.readthedocs.io/en/stable/styles.html) — Styles may be shared. Our check uses numbers, not the impression created by formatting.
- [openpyxl.readthedocs.io · worksheet_properties.html](https://openpyxl.readthedocs.io/en/stable/worksheet_properties.html) — Worksheet properties include tab color. We make no claim about presentation fidelity.
- [openpyxl.readthedocs.io · editing_worksheets.html](https://openpyxl.readthedocs.io/en/stable/editing_worksheets.html) — Structural edits can leave dependencies unmanaged. The fixture changes scalar cells only.
- [learn.microsoft.com · working-with-formulas](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/working-with-formulas) — SpreadsheetML distinguishes an expression from its cached cell value.
- [learn.microsoft.com · working-with-the-calculation-chain](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/working-with-the-calculation-chain) — The calculation chain records order. It does not establish correctness of the expression.
- [learn.microsoft.com · how-to-retrieve-the-values-of-cells-in-a-spreadsheet](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/how-to-retrieve-the-values-of-cells-in-a-spreadsheet) — Interpret cell types before comparing values. The fixture is restricted to numeric totals.
- [learn.microsoft.com · structure-of-a-spreadsheetml-document](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/structure-of-a-spreadsheetml-document) — A workbook references separate worksheet parts. Our audit checks four named sheets.
- [learn.microsoft.com · working-with-the-shared-string-table](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/working-with-the-shared-string-table) — Resolve shared strings before comparing the Hold flag. A raw index is not the business value.
- [help.libreoffice.org · start_parameters.html](https://help.libreoffice.org/latest/en-US/text/shared/guide/start_parameters.html) — Use an explicit output directory and isolated user installation for conversion.
- [help.libreoffice.org · 06080000.html](https://help.libreoffice.org/latest/en-US/text/scalc/01/06080000.html) — A recalculate command is distinct from loading stored values. The study uses a conversion round trip with fresh formula files.
- [arxiv.org · 2406.14991](https://arxiv.org/abs/2406.14991) — SpreadsheetBench describes multiple files per instruction. It evaluates a different task from perturbing an already returned workbook.
- [arxiv.org · 2507.04952v2](https://arxiv.org/abs/2507.04952v2) — ArtifactsBench separates aspects of artifact evaluation. Its results are not evidence about our spreadsheet error frequencies.
- [www.itl.nist.gov · pri333.htm](https://www.itl.nist.gov/div898/handbook/pri/section3/pri333.htm) — A two-level full factorial crosses high and low settings. The worked rectangle uses all four corners.
- [www.itl.nist.gov · pri3331.htm](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm) — A factorial design permits interaction contrasts. Our four diagnostic points are not a balanced factorial design.
- [www.itl.nist.gov · pri334.htm](https://www.itl.nist.gov/div898/handbook/pri/section3/pri334.htm) — A fraction of a full design changes what can be inferred. We optimize a finite cover, not regression coefficients.
- [www.itl.nist.gov · pri612.htm](https://www.itl.nist.gov/div898/handbook/pri/section6/pri612.htm) — Main-effects plots summarize marginal behavior. The additive counterexample motivates a direct interaction test.
- [www.nist.gov · practical-combinatorial-testing](https://www.nist.gov/publications/practical-combinatorial-testing) — Combinatorial testing motivates varying factors jointly. Covering selected faults differs from covering every input pair.
- [github.com · SpreadsheetBench](https://github.com/RUCKBReasoning/SpreadsheetBench) — The original project reports 912 instructions and 2,729 cases. These counts are distinct from its later Verified release.
