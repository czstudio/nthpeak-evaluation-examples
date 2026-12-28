# Evidence notes

The 31 source entries in [series.csv](series.csv) are separate catalog tables within one workbench release. They are correlated sources, not 31 independent replications. Read the first Dia block of each linked file. [dimensions.csv](dimensions.csv) records the original line number and selected column. [generators.csv](generators.csv) points into the dispatch file. The study used the tables below for different checks.

- 4014 and 4017 give different recorded values at M64. Preserve the values for reconstruction and review the discrepancy before use in a drawing exam.
- 4015 introduces M7, which loses support on a table holdout. 4034 does the same at four large diameters.
- 4161, 4162 and 7040 all have s_max at M10 × 1.5. Their three values show why one field name does not imply one answer.
- 4162, 15071 and 15072 point to the same flange generator. They account for all three zero-score series.
- 4036 starts directly at the header. It does not have a direct ISO4036 dispatch entry in this version. It belongs in the table analysis only.
- 8673, 8674, 8675, 8676 and 8765 illustrate pitch-specific records. 21670 contains both plain and pitch-qualified designations.
- 4016, 4018, 4032, 4033, 4035, 7041, 7043, 7719, 7720, 10511, 10512, 10513, 10663, 12125 and 12126 supply comparison votes and examples of the four column conventions.

## Related work and methodological limits

These links are background reading. The empirical numbers above are computed from the catalog. We consulted the paper abstracts for scope.

1. [SketchGraphs](https://arxiv.org/abs/2007.08506) represents primitives and constraints. Sharing one dimension is weaker than sharing a sketch.
2. [DeepCAD](https://arxiv.org/abs/2105.09492) represents the modeling operation sequence. A tabular hit cannot establish recovery of that sequence.
3. [Computer-Aided Design as Language](https://arxiv.org/abs/2105.02769) concerns generation of structured sketches. Our input is a scalar.
4. [Shortcut learning](https://arxiv.org/abs/2004.07780) motivates testing whether an easier cue suffices on a particular distribution.
5. [Counterfactually augmented data](https://arxiv.org/abs/1909.12434) motivates controlled differences. Our catalog pairs can differ in many properties and are not causal interventions.
6. [Do ImageNet classifiers generalize to ImageNet?](https://arxiv.org/abs/1902.10811) examines new test sets. Here the proposed private redraw is future work.
7. [Revisiting CIFAR-10 generalization](https://arxiv.org/abs/1806.00451) motivates a fresh sample after repeated test use.
8. [Test set label errors](https://arxiv.org/abs/2103.14749) motivates manual review of unusual entries. A rare value is not proof of an error.
9. [Reassessing ImageNet labels](https://arxiv.org/abs/2006.07159) illustrates how labeling procedures affect interpretation.
10. [Training data deduplication](https://arxiv.org/abs/2107.06499) concerns repeated text. Our experiment measures shared parameter values and makes no inference about copied files.
