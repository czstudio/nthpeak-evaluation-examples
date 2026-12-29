---
pretty_name: nthpeak Evaluation & Harbor Verifier Controls (v1.5.0)
license: cc-by-4.0
language:
  - en
size_categories:
  - n<1K
task_categories:
  - text-generation
  - visual-question-answering
  - tabular-classification
tags:
  - rl-environments
  - harbor
  - agent-evaluation
  - coding-agents
  - scientific-computing
  - computer-use
  - cad-dxf
  - deterministic-verifiers
  - reward-hacking
---

# Dataset Card for `nthpeak-evaluation-examples` (v1.5.0)

> **Historical scope.** This card describes the nine controls in [v1.5.0](https://github.com/czstudio/nthpeak-evaluation-examples/tree/v1.5.0). The current repository also includes studies based on third-party sources with their own terms. See [the synthetic evaluation tables](../studies/synthetic-data.md) for the v1.22.1 CSVs.

**Organization:** [nthpeak](https://www.nthpeak.tech/) (publishing academically as **[tokenwave](https://tokenwave.ai/research/)** — authors of *MMMU*, *MMMU-Pro*, *MMLU-Pro*, *SuperGPQA*, *NL2Repo-Pro*, *SWE-CoWork*, *TestEngineerBench*, *Workflow-GYM*, and *OpenCoder*).  
**Repository:** `https://github.com/czstudio/nthpeak-evaluation-examples`  
**Harbor RL Environment Specification:** `https://www.nthpeak.tech/harbor-environments`  
**Enterprise Procurement & Provenance:** `https://www.nthpeak.tech/procurement`  
**Machine-Readable Commercial Manifest:** `https://www.nthpeak.tech/catalog.json`

## Summary

`nthpeak-evaluation-examples` (v1.5.0) contains **nine self-contained synthetic verification controls** designed to audit evaluation harnesses and RLVR reward functions for **false-positive reward hacking and silent regressions** before running costly frontier-model evaluations:

1. **Repository Code Repair (`coding/`):** Two patches both score `3/4` while one breaks cross-account retries; includes exhaustive 9,840-trace enumeration.
2. **Harbor CAD DXF Wall-Clearance Control (`harbor_cad/`):** Standard Harbor directory (`task.toml`, `instruction.md`, `environment/`, `solution/`, `tests/`) proving `nop=0.0`, `shortcut=0.0` (`3.70 mm` outer edge tear-out despite valid `80.0 mm` pitch), and `oracle=1.0` (`6.70 mm` clearance).
3. **Spreadsheet Formula & Flag Integrity (`agents/workbook-audit.zip`):** Two edited `.xlsx` workbooks both display `60`; changing quantity from `5 -> 6` recalculates to `72` vs. `60`.
4. **Scientific Numerical Replay (`science/`):** Population (`1.632993 ms`) vs. sample (`2.000000 ms`) standard deviation and five near-zero tolerance boundary controls.
5. **Fourier Bin-vs-Hertz Units (`experiments/spectrum.py`):** Treating FFT bin indices as Hz passes `9/24` synthetic cases vs. `24/24` under proper `fs / N` conversion.
6. **Multimodal Chart Legend Leakage (`charts/legend-test.zip`):** Pixel-verified paired charts isolating legend leakage from visual curve reading.
7. **Long-Context Policy Citation Applicability (`context/`):** 24 prompt permutations proving exact numeric extraction (`$150`) can still cite a superseded policy (`0/24` joint checks).
8. **Pass@k Retry Concentration (`experiments/retries.py`):** Identical `25%` per-attempt accuracy yielding `25%` vs. `100%` task coverage at `k = 4`.
9. **Best-of-N Candidate Selection Bias (`experiments/selection.py`):** `64.85%` false-discovery rate when selecting best of 50 fair-coin candidates at `>=15/20`.

## Run the archived examples

```sh
git clone --branch v1.5.0 --single-branch https://github.com/czstudio/nthpeak-evaluation-examples.git
cd nthpeak-evaluation-examples
uv run reproduce.py
```

## Split Isolation & Commercial Licensing

The nine exercises covered by this historical card are **public synthetic controls** (`CC-BY-4.0` documentation/data, permissive reference scripts) with public expected outputs. **Never include these examples in private holdout benchmarks.**

Commercial Harbor RL environments and evaluation splits across **48 collections** (Coding/SWE, Multi-Role Cowork, Desktop GUI VMs, Scientific Computing & RSI, Cybersecurity, CAD/PCB, and 128K+ Long Context) are licensed separately via **[nthpeak](https://www.nthpeak.tech/procurement)** (`contact@nthpeak.tech`).
