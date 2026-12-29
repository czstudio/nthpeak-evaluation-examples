# Methods and evaluation context

All numerical results in this study are synthetic. The following references describe benchmark construction, execution, scoring or costs. No quoted rate is used in our simulation.

1. [Overview - Harbor](https://harborframework.com/docs/tasks) — Harbor specifies an instruction, an environment and a test script. A trial is an agent attempt, so a reusable task and a billed attempt are different units.

2. [Terminal-Bench 2.0 and Harbor | TERMINAL-BENCH](https://www.tbench.ai/news/announcement-2-0) — A task dependent on an external video service could work one day and fail the next. A task’s useful lifetime can end without an agent change.

3. [Evaluation - SWE-bench](https://www.swebench.com/SWE-bench/guides/evaluation/) — The SWE-bench harness supports Docker image caching and warns that reusing result identifiers can replay an old outcome even after a diff changes.

4. [Docker build cache | Docker Docs](https://docs.docker.com/build/cache/) — Docker reuses build work through its cache. Timing a warm rebuild answers a different question from timing a fresh worker.

5. [AWS Fargate Pricing](https://aws.amazon.com/fargate/pricing/) — Fargate counts container image download time toward billed duration and describes per-second Linux pricing with a one-minute floor.

6. [Pricing | E2B — The AI Agent Cloud](https://e2b.dev/pricing) — E2B defines run hours as total sandbox runtime. One hundred parallel sandboxes active for ten hours amount to a thousand sandbox-hours.

7. [Pricing: Pay per second for GPUs and CPUs | Modal](https://modal.com/pricing) — Modal describes its physical CPU core as two vCPU equivalents and specifies a minimum per container. Comparing a core price directly with a vCPU price is unsafe.

8. [Daytona - Secure Infrastructure for Running AI-Generated Code](https://www.daytona.io/pricing) — Daytona distinguishes compute and storage resource units and publishes separate preemptible and on-demand categories. An hourly headline alone omits configuration.

9. [Cloud Run pricing | Google Cloud](https://docs.cloud.google.com/run/pricing) — Cloud Run describes concurrent requests sharing an instance’s allocated CPU and memory. Dedicated per-trial isolation changes which savings are feasible.

10. [Infrastructure noise in agentic coding evals \ Anthropic](https://www.anthropic.com/engineering/infrastructure-noise) — On Terminal-Bench 2.0 Anthropic saw infrastructure errors fall from 5.8% under strict limits to 2.1% at threefold headroom. Uncapped resources also changed success rates.

11. [How we built our multi-agent research system \ Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system) — Anthropic reported approximately 15 times the chat token consumption in its multi-agent research setup. That ratio is application-specific.

12. [Effective harnesses for long-running agents \ Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — Anthropic’s long-task harness uses progress records and Git history to reorient later sessions. Maintaining state across sessions is separate from resetting unrelated trials.

13. [Building effective AI agents \ Anthropic](https://www.anthropic.com/engineering/building-effective-agents) — The authors favor workflows for predictable, well-defined paths and agents when flexible decisions justify complexity. The comparison suggests a cheaper baseline to price.

14. [AI Agents That Matter](https://arxiv.org/abs/2407.01502) — AI Agents That Matter demonstrates joint optimization of cost and accuracy and warns that benchmark and deployment objectives can diverge.

15. [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](https://arxiv.org/abs/2407.18901) — The authors distinguish the nine-app engine from 750 evaluation tasks. The same platform can support many separately specified tasks.

16. [$τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045) — τ-bench uses a model to simulate the user and grades the resulting state. A deployment of this design can incur inference for both sides.

17. [SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering?](https://arxiv.org/abs/2502.12115) — SWE-Lancer uses end-to-end tests checked by engineers for implementation tasks and past manager choices for managerial tasks. These require different maintenance work.

18. [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — SWE-agent studies interface design as an input to performance. A changed interface can alter outcomes even when the issue text is fixed.

19. [Measuring the performance of our models on real-world tasks  | OpenAI](https://openai.com/index/gdpval/) — GDPval’s first release comprises 1,320 tasks across 44 occupations, with 220 in the public gold set. It explicitly limits claims about iterative work.

20. [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity - METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) — METR measured completion time on 246 real issues with 16 experienced developers. Time spent in a tool cannot substitute for accepted work per hour.

21. [SWE-bench experiments · 17 Feb 2026 mini-SWE-agent v2.0.0 slice](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified) — The 59 issues unresolved by all 11 runs consumed 40,057 recorded API calls. This retrospective grouping cannot identify future failures before execution.

22. [Introducing SWE-bench Verified | OpenAI](https://openai.com/index/introducing-swe-bench-verified/) — Verified’s 500 examples were selected after human screening, including a deliberate effort to retain harder issues. The mixture is a design choice.

23. [Why we no longer evaluate SWE-bench Verified | OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) — OpenAI selected 138 tasks on which o3 was inconsistent over 64 attempts. The reported 59.4% problem rate is conditional on that selection.

24. [SWE-Bench+: Enhanced Coding Benchmark for LLMs](https://arxiv.org/abs/2410.06992) — SWE-Bench+ reviewed SWE-Agent plus GPT-4 successes and flagged potentially inadequate tests. Auditing failures alone would miss these.

25. [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/abs/2305.01210) — The expanded HumanEval+ tests reversed some comparisons involving ChatGPT. Keeping the candidate code fixed while changing tests can change a rank.

26. [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110) — HELM evaluates seven metrics across sixteen core scenarios when possible. It makes incomplete coverage explicit.

27. [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499) — METR’s 50% horizon is expressed in human task duration. It does not directly measure wall-clock time an agent remains active.
