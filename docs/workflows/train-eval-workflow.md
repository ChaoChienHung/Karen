# Train & Eval Workflow

本文件把日常協作需要「可執行」的流程固定下來，讓不同人/不同時間的變更能一致落地。產物與指標的精確定義見 [specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)；快速上手指令見根目錄 `README.md`。

> 以下 `Generation/`、`runs/`、`evaluation/`、`scripts/`、`checkpoints/` 都在 `experiments/` 底下，Python 指令也從那裡執行。

## 訓練（Training）

- 唯一入口：`python -m Generation.<家族>.<變體>.train`
- 典型決策點
  - 選擇模型：`--arch <arch>`
  - 選擇引擎：`--engine trainer|loop`
  - 選擇 run / job 名稱：`--run_name <name>`（產物以 `runs/<name>/` 為 SSOT，並鏡像於 `Generation/jobs/<name>/`）
  - dataset 來源：`--dataset_path ...` 或下載到 `Generation/data/raw_data/` 後再指向本地路徑

### Run / Job 產物（必須落地）

`runs/<run_name>/`（與 `Generation/jobs/<job_name>/`）必須落地 `args.json`、`env.json`、`train.rank<RANK>.log`、`metrics.jsonl`；定義見 [specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)。

## 評估（Evaluation）

- 唯一入口：`python -m Generation.core.eval --run_dir runs/<run_name>`
- 輸出位置：`runs/<run_name>/eval/`，並自動鏡射記錄至 `Generation/core/eval/results/<eval_job_name>/`
  - `metrics.json`
  - `instruction_eval.jsonl`
  - `exact_match_eval.jsonl`
  - `smoke_generations.jsonl`

### 指標語意

loss/ppl 的 masking、聚合方式與跨 engine 對齊規則見 [specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)；調整 val_loss 定義或新增 metrics 欄位時必須先更新該 spec。

## 新增模組的協作流程

### 新增/修改 `--arch`（模型）

- 必須滿足
  - `python -m Generation.<家族>.<變體>.train --arch <new>` 可跑通（trainer 與/或 loop）
  - `python -m Generation.core.eval --run_dir runs/<run_name>` 能載入並產生 eval 產物
- 必須同步更新
  - `README.md`：Models 表與使用範例（新增 arch 的定位與注意事項）
  - [specs/architecture-spec.md](../specs/architecture-spec.md)：模組邊界（新增模型屬於 pretrained 或 scratch）
  - [rules/verification-rules.md](../rules/verification-rules.md)：新增驗收項（若有特殊依賴/權重治理）

### 新增/修改 `--engine`（訓練引擎）

- 必須滿足
  - 仍由 `python -m Generation.<家族>.<變體>.train --engine <new>` 觸發（不新增第二入口）
  - 產物仍落在 `runs/<run_name>/`，且 observability 檔案齊全
  - 指標語意可對齊（至少能對應到 Tier 1 masked loss/ppl）
- 必須同步更新
  - [specs/architecture-spec.md](../specs/architecture-spec.md)：engine 邊界與責任
  - [rules/non-regression-rules.md](../rules/non-regression-rules.md)：回歸檢查與常見踩雷點

### 新增 dataset / 調整 preprocessing

- 必須滿足
  - 同一份 preprocessing contract 同時支援 pretrained 與 scratch 路徑
  - tokenized cache 命名可辨識、可重用、可避免不同設定互相污染
- 必須同步更新
  - `Generation/docs/data.md` 與本文件：dataset contract（欄位、模板、labels masking）
  - [design/design-notes.md](../design/design-notes.md)：設計取捨（若涉及語意變更）；實驗紀錄用 [templates/experiment-log-templates.md](../templates/experiment-log-templates.md)

### 新增離線評估集 / benchmark recipe

- 離線 eval set：新增到 `evaluation/eval_sets/`，並在 [specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md) 記錄目的與評分方式
- 外部 benchmark：在 `scripts/bench/` 增加 recipe，所有產物（answers/judge/logs）集中到 `evaluation/`

## Web 儀表板與本地模型遊樂場（Web Dashboard & Sandbox）

### 啟動前端開發伺服器

```bash
cd app/web
npm install
npm run dev # 啟動 Express + Vite，服務於 http://localhost:3000
```

### 連接本地模型至 Sandbox

1. 啟動本地 SSE 串流服務：
   ```bash
   # 連接訓練產物
   python scripts/serve_local.py --run_dir runs/<run_name> --port 8000
   # 或以模擬模式測試前端串流
   python scripts/serve_local.py --mock --port 8000
   ```
2. 在 Sandbox 介面左上角選擇 Karen 本地模型（例如 `Karen Llama-2-7B` 或 `Karen GPT-2 Dev`）。
3. 前端後端 Express（Port 3000）會自動偵測 `local-` 模型前綴，並將 SSE 串流透明代理至 `http://127.0.0.1:8000`。

