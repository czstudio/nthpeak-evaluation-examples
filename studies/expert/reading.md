# Reading notes · 资料用途

Only the fictional policy and generated rows enter the counts. Vendor pages describe public tasks, not comparative evidence. No private deliveries were evaluated.

- [RFC 3339 §4.2 defines a numeric offset as local time minus UTC. The sign is decisive in the counterexample.](https://www.rfc-editor.org/rfc/rfc3339.html)

- [RFC 9557 adds zone information. These cases specify numeric offsets only and do not infer regional rules.](https://www.rfc-editor.org/rfc/rfc9557.html)

- [Python datetime comparisons use aware instants. The local-clock fault deliberately discards that information.](https://docs.python.org/3/library/datetime.html)

- [zoneinfo supports fold during repeated hours. This grid excludes transitions and tests fixed offsets alone.](https://docs.python.org/3/library/zoneinfo.html)

- [PEP 495 separates ambiguous local times. A missing timestamp is a different defect from an ambiguous one.](https://peps.python.org/pep-0495/)

- [PEP 615 explains the source of zone data. Record the data version if extending to named zones.](https://peps.python.org/pep-0615/)

- [The IANA database changes over time. Named-zone exercises should freeze the relevant version.](https://www.iana.org/time-zones)

- [SQLite subtracts a supplied offset to compute UTC. Used as a cross-check against the Python generator.](https://www.sqlite.org/lang_datefunc.html)

- [PostgreSQL timestamp without time zone can ignore zone indications. A wrong output alone cannot locate a processing fault.](https://www.postgresql.org/docs/current/datatype-datetime.html)

- [PostgreSQL AT TIME ZONE depends on input type. Keep the original field type in an audit.](https://www.postgresql.org/docs/current/functions-datetime.html)

- [NIST acceptance sampling deals with lot decisions. Diagnostic cases do not supply an unbiased estimate for the lot.](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc21.htm)

- [NIST distinguishes single, double and sequential sampling. Here all row IDs are chosen before responses arrive.](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm)

- [NIST on designing acceptance plans. The event we count is distinguishing rules, not accepting a batch.](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc23.htm)

- [NIST combinatorial testing motivates controlled interactions. Each row here also carries expected decisions.](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software)

- [EvalPlus examines how additional tests reveal errors. The present grid counts named faults, not new code execution outcomes.](https://arxiv.org/abs/2305.01210)

- [SWE-CoWork v1, Figure 3, provides a field-level change after clarification. No benchmark scores enter the toy policy.](https://arxiv.org/abs/2611.20218)

- [τ-bench evaluates policy-guided tool use by state. Our diagnostic uses only the final action label.](https://arxiv.org/abs/2406.12045)

- [τ²-bench adds shared control. This fixed table does not model a user who changes the input after an answer.](https://arxiv.org/abs/2506.07982)

- [SciPy milp finds candidate panels. The standard-library certificate checks their size without trusting the solver.](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html)

- [itertools.combinations enumerates panels without replacement. IDs remain distinct even if response vectors coincide.](https://docs.python.org/3/library/itertools.html)

- [math.comb supplies exact denominators for the sampling and inclusion-exclusion checks.](https://docs.python.org/3/library/math.html)

- [Counter stores integer multiplicities of covered pairs, not probabilities rounded during iteration.](https://docs.python.org/3/library/collections.html)

- [Surge AI describes DAYJOB Accounting assignments across many files. File count and independent decision count differ.](https://www.surgehq.ai/benchmarks/dayjob-accounting)

- [Mercor APEX-SWE describes observability and integration tasks. Evidence available at decision time matters for a pilot.](https://github.com/Mercor-Intelligence/apex-swe)

- [pytest parametrization illustrates how to create many rows from one template. Repeated rows need a family identifier.](https://docs.pytest.org/en/stable/how-to/parametrize.html)

- [Ribeiro et al., CheckList (ACL 2020), motivates behavioral controls, including changes that should preserve a decision.](https://aclanthology.org/2020.acl-main.442/)
