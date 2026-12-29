# Synthetic data generation and filtering

These publications motivate the distinction between sample count and coverage. The exact figures come only from our enumeration.

1. [Self-Instruct](https://arxiv.org/abs/2212.10560) — Self-Instruct bootstraps instruction data by having a model generate tasks and filter invalid or low-quality examples

2. [WizardLM](https://arxiv.org/abs/2304.12244) — Evol-Instruct increases instruction complexity through iterative mutation of seed prompts

3. [Orca](https://arxiv.org/abs/2306.02707) — Orca trains on explanation traces from stronger models and reports gains from richer teacher signals

4. [Textbooks Are All You Need](https://arxiv.org/abs/2306.11644) — Phi-1 used 6B selected web tokens and 1B synthetic tokens. The 1.3B model reported 50.6% HumanEval and 55.5% MBPP pass@1.

5. [Phi-3 Technical Report](https://arxiv.org/abs/2404.14219) — Phi-3 reports that synthetic data and filtering were central to a small model that performs strongly for its size

6. [UltraChat](https://arxiv.org/abs/2305.14233) — UltraChat uses multi-turn conversations generated through a teacher model and filtering

7. [Constitutional AI](https://arxiv.org/abs/2212.08073) — Constitutional AI uses written principles and model-generated critiques or revisions to reduce reliance on human preference labels

8. [Self-Alignment with Instruction Backtranslation](https://arxiv.org/abs/2308.06259) — Self-Alignment with Instruction Backtranslation generates instructions from documents and filters synthetic demonstrations

9. [Orca 2](https://arxiv.org/abs/2311.11045) — Orca 2 varies prompting strategies to teach small models different reasoning processes rather than copying one response format

10. [TinyStories](https://arxiv.org/abs/2305.07759) — TinyStories shows that a small synthetic-style corpus can train coherent small language models when vocabulary and domain are constrained

11. [The False Promise of Imitating Proprietary LLMs](https://arxiv.org/abs/2305.15717) — Across 1.5B–13B students, imitation impressed crowd workers while leaving large gaps on tasks poorly covered by training examples.

12. [The Curse of Recursion](https://arxiv.org/abs/2305.17493) — Model collapse research shows recursively generated training data can remove distributional tails and reduce model quality

13. [Nemotron-4 340B Technical Report](https://arxiv.org/abs/2406.11704) — Nemotron-4 presents a pipeline for generating synthetic data for instruction tuning and preference optimization

14. [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) — Self-Rewarding Language Models use the model as a judge to create preference signals and iterate self-alignment

15. [Self-Play Fine-Tuning](https://arxiv.org/abs/2401.01335) — SPIN uses generations from the previous iteration as alternatives to human demonstrations.

16. [STaR](https://arxiv.org/abs/2203.14465) — STaR uses only rationales that lead to correct answers, showing that filtering and outcome checks can matter as much as generation volume

17. [Reinforced Self-Training (ReST) for Language Modeling](https://arxiv.org/abs/2308.08998) — ReST shows that successful rollouts can be collected into an offline training set and reused across iterations

18. [Magpie](https://arxiv.org/abs/2406.08464) — Magpie studies self-synthesized instruction data from aligned models and reports sensitivity to model family and data filtering

19. [DataComp-LM](https://arxiv.org/abs/2406.11794) — DataComp-LM finds that dataset curation choices can matter as much as raw token count in controlled language-model training

20. [The FineWeb Datasets](https://arxiv.org/abs/2406.17557) — FineWeb reports that deduplication filtering and quality controls change the usefulness of a web-scale pretraining corpus

21. [Best Practices and Lessons Learned on Synthetic Data](https://arxiv.org/abs/2404.07503) — The review identifies factuality and fidelity as distinct quality concerns in synthetic data.

22. [LIMA: Less Is More for Alignment](https://arxiv.org/abs/2305.11206) — LIMA fine-tuned a 65B LLaMA model on 1,000 curated examples with supervised loss alone.

23. [NIST combinatorial testing](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software) — Covering interactions of one strength does not ensure coverage at higher strengths.
