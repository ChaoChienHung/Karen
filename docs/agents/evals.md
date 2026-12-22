# Agent Evals

Explicit acceptance criteria and verification gates for agent-driven edits and automated workflows in Karen.

## Baseline Engineering Gates

Per-check commands live in [AGENTS.md](../../AGENTS.md) (Commands); the change checklist lives in [rules/verification-rules.md](../rules/verification-rules.md). The full gate is:

- `python -m Generation.<家族>.<變體>.train --help` and `python -m Generation.core.eval --help` — both entrypoints still import and parse flags.
- `python -m Generation.core.eval --run_dir runs/<run_name>` on a smoke run — writes `runs/<run_name>/eval/metrics.json` and the per-example JSONL files.
- `cd app/web && npm run lint && npm run build` — zero type errors; the dashboard builds (only when `app/web/` changed).

## Workflow Eval Criteria

1. **Correctness / Schema**: a new training run still writes `args.json`, `env.json`, `train.rank<RANK>.log`, and `metrics.jsonl`; any new metric field is defined in [specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md).
2. **Boundary safety**: no second train/eval entrypoint; no large data, weights, or caches committed under `Generation/`, `Generation/data/`, or `checkpoints/`; Tier 3 outputs land only under `evaluation/`.
3. **Degradation & Reviewability**: failures surface in `train.rank<RANK>.log` or `evaluation/logs/` rather than silently; results are reviewable from `runs/<run_name>/` and `evaluation/` alone, without secrets.
