# Agent Workflows

Tool-agnostic workflow lifecycle (`Scope → Build → Eval → Schedule`) for designing, grading, and scheduling recurring agent tasks in Karen.

## Scope → Build → Eval → Schedule

1. **Scope**: Define a minimal v0 boundary—target inputs, allowed write paths, read-only sources, and explicit non-goals.
2. **Build**: Reuse existing shared modules (`Generation.<家族>.<變體>.train`, `Generation.core.eval`, `scripts/bench/`, `Generation/core/rewards/`) and the shared preprocessing pipeline rather than ad-hoc scripts.
3. **Eval**: Verify manually against [evals.md](evals.md) criteria before automating.
4. **Schedule**: Only after manual runs pass Eval consistently, attach a schedule or batch cadence (for example a Slurm template in `scripts/train/`) and route summaries to a reviewable output folder (`runs/` or `evaluation/`).

## Candidate Workflows & Next Directions

- **Smoke train + eval**: tiny dataset → `python -m Generation.<家族>.<變體>.train --arch gpt2-dev` → `python -m Generation.core.eval --run_dir runs/<run_name>`; Eval gate: observability files and `eval/metrics.json` exist (see the smoke-test task in `TODO.md`).
- **Tier 3 benchmark run**: `scripts/bench/*.py print_cmds --run_name <run_name>` → answers and judge outputs under `evaluation/results/`; Eval gate: outputs reviewable, logs scrubbed of secrets.
- **Next Directions**: unit tests and CI (lint + unit tests + smoke train/eval) as deterministic gates, tracked in `TODO.md`.
