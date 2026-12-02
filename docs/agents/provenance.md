# Provenance & Failure Log

Record recurring agent pitfalls, failed prompts/experiments, and the durable guardrails created in response. Research-level failures (model behavior, data quality) belong in `INSIGHT.md`, not here.

| Date | Workflow / Change | What was tried / failed | Durable fix / Guardrail |
| --- | --- | --- | --- |
| 2026-12-02 | Documentation restructure | Doc map was duplicated across `AGENTS.md`, `docs/doc-map.md`, and `docs/dev-notes.md`, and drifted (e.g. `docs/readme.md` linked an absolute path on another machine) | Single Documentation ownership map in `README.md`; `docs/README.md` routes by feature; sync procedure in [workflows/documentation-sync-workflow.md](../workflows/documentation-sync-workflow.md) |

<!-- Append new rows above as workflows evolve. -->
