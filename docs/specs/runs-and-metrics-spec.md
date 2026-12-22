# Runs & Metrics Spec

本文件定義 `runs/<run_name>/` 的觀測檔、評估 tiers 與產物布局，以及指標語意。模組邊界見 [architecture-spec.md](architecture-spec.md)；Jobs 鏡像布局見 `Generation/docs/jobs.md`；操作步驟見 [workflows/train-eval-workflow.md](../workflows/train-eval-workflow.md)。

> 以下 `Generation/`、`runs/`、`evaluation/`、`scripts/`、`checkpoints/` 都在 `experiments/` 底下，Python 指令也從那裡執行。

## Training Observability（Logging / Metrics）

每次訓練會在 `runs/<run_name>/` 產出可追溯的觀測檔，方便長跑與事後比較（兩個 engine 行為一致；同時鏡像於 `Generation/jobs/<job_name>/`）：

- `args.json`：當次 run 的 CLI 參數快照
- `env.json`：環境快照（python/torch/transformers/cuda、DDP rank/world size、git commit）
- `train.rank<RANK>.log`：訓練 log（DDP 每個 rank 一份；rank 0 另外會輸出到 stdout；位於 `logs/` 或根目錄）
- `metrics.jsonl`：訓練/評估的逐筆 metrics（JSON Lines，適合 grep / 後處理 / 繪圖）

Trainer/loop 的 checkpoint/最終權重可以不同，但「可追溯的觀測檔」必須一致，且 `metrics.jsonl` 為本地 SSOT。

Wandb：

- 預設關閉；用 `--wandb` 或 `WANDB_ENABLED=1` 啟用
- 啟用時會同步把 `train_loss/val_loss` 等指標上報（仍以 `runs/<run_name>/metrics.jsonl` 作為本地真實來源）

## Evaluation Tiers

Goal: a single evaluation entrypoint that outputs both Tier 1 (loss/ppl) and Tier 2 (instruction-follow offline tests) results, so experiments are comparable across pretrained and dev (from-scratch) models.

- Tier 0: Smoke test (prompt → generation snapshot)
  - Purpose: ensure generation works, formatting doesn't collapse, sanity-check responses after training.
  - Output: JSONL of prompts + generations for quick manual inspection.
- Tier 1: Validation loss / perplexity
  - Purpose: stable, cheap, reproducible metric.
  - Note: for SFT-style data, compute loss/ppl only on `labels != -100` tokens (response tokens).
  - Output: `runs/<run_name>/eval/metrics.json`
- Tier 2: Instruction-follow offline eval set
  - Purpose: approximate "instruction-follow" quality without external judges.
  - Track two kinds of tasks:
    - Format/constraint tasks: JSON validity, required keys, regex match rate.
    - Answerable tasks: simple extraction/classification with deterministic scoring (exact match / normalized match).
  - Output:
    - `runs/<run_name>/eval/instruction_eval.jsonl` (per-example outputs + scores)
    - `runs/<run_name>/eval/metrics.json` (aggregate metrics)
- Tier 3: External benchmarks / LLM-as-a-judge (future)
  - Examples: MT-Bench / AlpacaEval2 style comparisons.
  - Run as external recipes (`scripts/bench/`) and store outputs under `evaluation/`.
  - Requires: judge model + prompt templates + higher cost; do later after Tier 1/2 are stable.

## Default Artifacts Layout

- Training outputs: `runs/<run_name>/`
- Evaluation outputs: `runs/<run_name>/eval/`（並鏡射記錄至 `Generation/core/eval/results/<eval_job_name>/`）
  - `metrics.json`
  - `instruction_eval.jsonl`
  - `exact_match_eval.jsonl`
  - `smoke_generations.jsonl`
- Smoke test is enabled by default and writes `smoke_generations.jsonl` (disable with `--no_smoke`).
- Exact match is enabled by default and writes `exact_match_eval.jsonl` (disable with `--no_exact_match`).
- Tier 3 outputs: `evaluation/results/model_answers/<run_name>/`, `evaluation/results/judge/<judge_name>/`, `evaluation/logs/`

## 指標語意（避免跨 engine 不可比）

- SFT 類資料的 loss/ppl 預期只計算 `labels != -100` 的 tokens（response tokens）
- 若在 training loop 內新增/調整 val_loss 定義，或新增任何 metrics 欄位，必須在此文件更新：
  - 聚合方式（token-weighted / batch mean / micro/macro）
  - masking 規則（哪些 tokens 會被排除）
  - 與 `Generation.core.eval` 的 Tier 1 是否一致；若不可比，寫出差異與原因
