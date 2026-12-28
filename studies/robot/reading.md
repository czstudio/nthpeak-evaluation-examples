# Reading notes and boundaries

## Primary observations

1. [UCI Robot Execution Failures](https://doi.org/10.24432/C5M89N) defines five learning problems. Their labels cannot be merged as one classification vocabulary.
2. [UCI metadata](https://archive.ics.uci.edu/api/dataset?id=138) specifies the 315 ms window and the six measured channels. It does not give an independent trial ID.
3. [Original archive](https://archive.ics.uci.edu/static/public/138/robot+execution+failures.zip) contains the five data files below. We compared their numerical inputs with labels excluded.
4. lp1.data supplies the 88-record task without a repeated whole window. It isolates the within-record effect.
5. lp2.data supplies the transfer classes. Record 37 is the single exact mismatch against the first 47 LP5 entries.
6. lp3.data supplies part-position labels. The vector sequence is identical to LP2 in file order.
7. lp4.data supplies all 117 inputs found at positions 48–164 of LP5.
8. lp5.data positions 45 and 46 have conflicting labels on identical inputs. Preserve both when auditing the source.
9. The archive's robot description, sections 4–9, documents separate problems, normal classes, window layout and class counts. The parser reads the actual files starting at the first label.

## Methods consulted

10. [Grouped cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) motivates separating groups that share a dependence source.
11. [LeaveOneGroupOut](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.LeaveOneGroupOut.html) removes a whole group per iteration. We implement the exclusion directly.
12. [GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html) can be useful for larger private ledgers when fitting one model per group is expensive.
13. [GroupShuffleSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupShuffleSplit.html) sizes draws by groups. Our hypothetical sample fixes the record count instead.
14. [TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) separates earlier and later observations. Our symmetric exclusion radius is a descriptive control, not a forecasting protocol.
15. [Permutation scores](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.permutation_test_score.html) contrast observed and shuffled predictions. We permute labels across records, not inside records, and derive the expectation only.
16. [Nearest-neighbor classification](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsClassifier.html) notes ordering effects when neighbors tie. We split the credit exactly.
17. [SciPy distance definitions](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.distance.cdist.html) distinguish squared Euclidean and city-block distance. Our implementation uses integers.

## What a recovery study would need

18. [DAgger](https://proceedings.mlr.press/v15/ross11a.html) concerns learning on states reached by the policy. A fixed post-detection window does not show that rollout.
19. [HG-DAgger](https://arxiv.org/abs/1810.02890) makes expert control relevant to data collection. A force sample cannot timestamp a handoff on its own.
20. [DROID](https://arxiv.org/abs/2403.12945) motivates recording the environment and data-collection context before claiming cross-site generalization.
21. [Open X-Embodiment](https://arxiv.org/abs/2310.08864) motivates preserving dataset and robot identity when combining sources.
22. [Diffusion Policy](https://arxiv.org/abs/2303.04137) studies action generation. Our point classifier observes no actions.
23. [Fine-grained bimanual manipulation](https://arxiv.org/abs/2304.13705) emphasizes coordinated control. Contact classification and executing a correction require different observations.
24. [BC-Z](https://arxiv.org/abs/2202.02005) concerns generalization to new tasks. Leaving out a record within an existing task does not test this.

Only the five UCI data files contribute observations. Background paper links were reviewed at the abstract level. We do not evaluate the policies or datasets in those papers.
