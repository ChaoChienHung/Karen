# Non-regression Rules（如何驗證與常見踩雷點）

本文件補足 [AGENTS.md](../../AGENTS.md) 不可退化約束的「如何驗證」與常見踩雷點，作為日常改動時的回歸指南。驗收清單見 [verification-rules.md](verification-rules.md)。

## 入口與產物

- 不要繞過共用程式，也不要新增第二套評估入口
  - 訓練：各變體有自己的 `train.py`，但訓練迴圈、資料管線與 run 版面只能來自 `Generation/core/`
  - 評估：只能是 `python -m Generation.core.eval --run_dir runs/<run_name>`
- 不要讓產物散落根目錄
  - 任何訓練/評估落地，都以 `runs/<run_name>/` 為中心
  - 外部 benchmark 產物集中到 `evaluation/`

## Metrics 語意一致性

- `metrics.jsonl` 是本地 SSOT：任何新指標都應可在此串流中被追溯
- 修改 loss/ppl 定義時，必須能回答：
  - 是否使用 `labels != -100` 的 masking 規則
  - 聚合方式是 token-weighted 還是 batch mean
  - 與 `Generation.core.eval` 的 Tier 1 是否可比；若不可比，在 [specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md) 明確寫出差異與原因

## 資料與快取治理

- `Generation/` 的程式資料夾不放靜態測資或大型資料檔
- `Generation/data/`、`checkpoints/` 的大型快取/權重預設不進 Git
- preprocessing cache 的命名需足以區分 tokenizer/max_length/seed/split ratios，避免快取互相污染

## Wandb / Secrets

- wandb 預設關閉；啟用必須是 opt-in（flag 或 env var）
- 不提交任何 token/API key；若 logs/benchmark outputs 出現敏感資訊，需先清理再納入版本控制

## Web Dashboard & 本地推論服務

- 前端產物治理：`app/web/node_modules/` 與 `app/web/dist/` 不進 Git
- 本地模型推論：透過 `scripts/serve_local.py` 解耦，不影響訓練/評估核心管線
- API 密鑰防護：`app/web/.env.local` 預設被 `.gitignore` 排除，切勿將 `GEMINI_API_KEY` 等雲端金鑰 commit 進版本控制
