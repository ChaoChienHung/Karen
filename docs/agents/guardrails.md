# Agent Guardrails

This document complements [AGENTS.md](../../AGENTS.md) with tool-agnostic boundaries across any AI coding agent (Antigravity, Claude Code, Codex, Cursor, etc.).

## Soft Rules vs. Hard Guardrails

Keep judgment-based preferences in Markdown prose; enforce non-negotiable invariants with deterministic scripts, schemas, hooks, or automated tests.

| Layer | Purpose | Where it lives in Karen |
| --- | --- | --- |
| **Soft Rules (Prose)** | Collaboration roles, design trade-offs, review habits | `AGENTS.md`, [rules/collaboration-rules.md](../rules/collaboration-rules.md), [design/design-notes.md](../design/design-notes.md) |
| **Hard Guardrails (Deterministic)** | Catch entrypoint regressions, run-artifact drift, type errors, committed secrets or caches | `python -m Generation.<家族>.<變體>.train --help`, `python -m Generation.core.eval --run_dir runs/<run_name>`, `cd app/web && npm run lint && npm run build`, `.gitignore` (`/runs/**`, caches, `app/web/.env.local`) |

There is no unit-test suite or CI yet; adding them is tracked in `TODO.md`. Until then, the observability files in `runs/<run_name>/` are the main artifact check.

## Non-Negotiable Boundaries

Repo-wide invariants live in [AGENTS.md](../../AGENTS.md) (Repo-wide non-regression invariants); how to verify them lives in [rules/non-regression-rules.md](../rules/non-regression-rules.md). Agent-specific boundaries:

- **Run artifacts are outputs, not sources**: never hand-edit files under `runs/<run_name>/` or `evaluation/results/` to make numbers look right; rerun the entrypoint instead.
- **Long or GPU-bound jobs**: do not launch full training, Slurm submissions (`sbatch`), or paid judge/API benchmark runs without explicit approval; prefer `gpt2-dev`/`llama-dev` or `scripts/serve_local.py --mock` for smoke checks.
- **Secrets and private data**: never write API keys into commands, logs, or committed files; scrub `evaluation/logs/` before committing.
