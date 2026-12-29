# Synthetic data coverage and retry testing

Run `python3 enumerate_cases.py` then `python3 verify.py` here in CPython 3.10+ with assertions on. The first script overwrites triples.csv and batch.csv. [Research notes](reading.md).

Continue the X,Y,X example at https://www.nthpeak.tech/blog/synthetic-data-expert-review. Three keys X,Y,Z each pay one unit once. The defective code ignores only consecutive repeats. With three events, it fails exactly on ABA with A different from B. Out of all 27 traces, six fail.

A panel consists of nine distinct traces. Each of the three position pairs must exhibit all nine ordered key pairs exactly once, including identical keys. With x,y,z encoded as 0,1,2, the rule z = −x−y mod 3 never generates ABA. The rule z = 1−x−y mod 3 generates three failing rows. Both match every two-position table of the uniform law when normalized. A panel is a Latin square. We enumerate all twelve by rows and independently reconstruct them as affine rules. One has zero failures, nine have two, two have three. There cannot be more than three because only three traces in each panel can have first equal to last.

batch.csv compares uniform independent draws, one uniformly random panel fixed for the batch with independent uniform draws inside it, choosing a new uniform panel independently per trace, and uniform sampling without replacement from all 27. Every method has the same single-trace marginal. The fixed-panel detection ceiling is 11/12 across random panels. This is a counterexample, not a claim about any actual model, service or supplier. Within a deliberately selected panel with a failing row the ceiling is one. A targeted XYX test detects this specific bug deterministically. The table will show detection for 1, 6, 10, 12 and 27 draws.

中文。对每种模板枚举九条记录，逐一核对三张两两位置表。先运行 enumerate_cases.py 生成数据，再用 verify.py 独立核验。固定模板和每次重新选模板的单次命中率相同，整批命中率不同。
