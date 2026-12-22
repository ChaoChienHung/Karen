# Design Notes

本文件記錄「為什麼這樣設計」：設計取捨與架構演進（living doc）。系統精確規格見 [specs/](../specs/)，例如 [runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)（觀測檔、評估 tiers、指標語意）；實驗紀錄範本見 [templates/experiment-log-templates.md](../templates/experiment-log-templates.md)；研究洞見見根目錄 `INSIGHT.md`。不可退化約束只引用 `AGENTS.md`，不在此複製。

## Training Observability 設計意圖

每次訓練在 `runs/<run_name>/` 落地 `args.json`、`env.json`、`train.rank<RANK>.log`、`metrics.jsonl`，目的是讓長跑實驗可追溯、事後可比較，且兩個 engine 行為一致；wandb 只作選配鏡像，本地真實來源仍是 `metrics.jsonl`。檔案定義見 [runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)，路徑與用法見 `README.md`。

## Benchmark 分層設計意圖

評估分成 Tier 0–3：Tier 0/1/2 留在 `python -m Generation.core.eval` 內，保持核心評估入口穩定、便宜、可重現；Tier 3（MT-Bench / AlpacaEval2 / LLM-as-a-judge）成本較高，作為 `scripts/bench/` 的外部 recipe，等 Tier 1/2 穩定後再做。各 tier 的定義與輸出見 [runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)。

## 評估與基準測試架構重構（Reorganization of Evaluation & Benchmark Assets）

### 1. 動機與目的 (Motivation & Rationale)
為了提升專案結構的工程化品質，我們將所有評估與基準測試相關的資源進行了集中重構。主要考量如下：
* **程式與資料解耦 (Decoupling Code and Data)**：原本的測試集存放在 `llm/eval_sets/` 中。然而，`Generation/` 是此專案的核心 Python 程式套件（Package），若夾帶靜態測試資料（JSONL），會使套件結構不夠純粹。因此我們將資料集移出套件，僅保留評估執行代碼於 `Generation/core/eval/` 內。
* **根目錄整潔度 (Root Cleanliness)**：先前執行測試產生的暫時性資源（如 `model_answer/`、`gpt-4o-mini/`、`benchmark/` 的 stdout 重導向日誌）散落在根目錄下，結構混亂。將其整合能大幅提升專案外觀的專業度。
* **評估資產可追溯性 (Traceability of Evaluation Assets)**：微調大模型是一項實驗導向的工作。將「評估測資」、「各模型生成答案 (Model Answers)」、「裁判模型評分 (Judge Annotations/Leaderboards)」與「運行日誌 (Logs)」統一收納，能讓實驗結果一目了然，便於 Git 版本控制與團隊協作。

### 2. 重構後目錄架構 (Directory Layout)
重構後的資源統一收納於 `experiments/evaluation/` 底下：
* **`evaluation/eval_sets/`**：存放本地離線評估的 Prompt 與預期答案（如 JSON 格式、精確匹配及 Smoke Test 測資）。
* **`evaluation/results/model_answers/`**：存放各模型對基準測試（AlpacaEval 2、MT-Bench）的原始生成文字，用於分析模型答題品質。
* **`evaluation/results/judge/gpt-4o-mini/`**：存放使用 `gpt-4o-mini` 作為 Judge 評分後的詳細 Annotations（含理由）與 Leaderboard 排行榜。
* **`evaluation/logs/`**：存放執行評估指令時產生的標準輸出日誌（如 `alpacaEval2.log`、`mt-bench.log`），便於排查執行過程中的 API 錯誤或 Gateway 問題。
* **`data/raw_data/`**（排除於 Git）：存放下載後的原始資料集檔案（如 Dolly-15k）。
* **`data/preprocessed/`**（排除於 Git）：存放經 Tokenize 與切分後的預處理資料集快取，自動按 Tokenizer 及長度命名，實現秒級重載。
* **`data/hf_datasets/`**（排除於 Git）：存放 Hugging Face 原始資料集快取。
* **`checkpoints/`**（除 `.gitkeep` 外排除於 Git）：存放預訓練模型與 Tokenizer 快取，以及合併後的權重檔。
  - `checkpoints/hf_models/`：預訓練模型快取。
  - `checkpoints/hf_tokenizers/`：Tokenizer 快取。
  - `checkpoints/merged/`：合併後的 LoRA 完整權重。
* **`scripts/download/`**：存放資料集下載腳本（如 `download_dolly.py`）。
* **`scripts/train/`**：存放用於 GPU 叢集排程的 Slurm 作業腳本範本（如 `submit_sbatch.sh` 與 `run_srun.sh`）。

## Web Dashboard & 本地推論橋接設計取捨（Web Dashboard & Local Model Bridge）

### 1. 設計動機
Karen 先前聚焦於訓練與離線基準評估（`Generation.<家族>.<變體>.train`、`Generation.core.eval`），缺乏即時互動與直觀對比的視覺化介面。透過整合 Google AI Studio 下載之 Karen Web 應用，賦予專案完整的互動式遊樂場（Sandbox）、模型庫（ModelHub）與跑分榜（Leaderboard）。

### 2. 架構取捨（Decoupling & SSE Proxy）
- **關注點分離**：前端儀表板（`app/web/`）獨立為 React 19 + Express 應用，不干擾核心 `Generation/` Python package。
- **統一串流協議（SSE）**：本地推論端採用 `scripts/serve_local.py`（FastAPI + Starlette StreamingResponse），透過 Server-Sent Events（`text/event-stream`）實作逐 token 低延遲輸出。
- **透明代理機制**：Express 後端於 `/api/compare/stream` 判斷模型前綴，當模型為 `local-*`（如 `local-karen-llama`、`local-karen-gpt2`）時，自動轉發至本地推論埠口（`127.0.0.1:8000`），對前端元件完全透明。
- **離線與模擬支援**：本地推論伺服器提供 `--mock` 模式，在無 GPU 或未載入權重環境下亦能進行完整的前後端即時串流展示與 UI 驗證。

## 實驗與應用分開（2026-12-22）

- `experiments/` 放訓練、評估和比較，`app/` 放使用者會用到的部分；`Generation/` 等資料夾整組移入 `experiments/`，彼此的相對路徑和入口不變。
- 2026-12-23：`Generation/` 改成 `Generation/`，依家族與變體分開（`GPT2/`、`Llama/` 各有 `pretrained/` 與 `scratch/`）。手寫的 `gpt2_dev`（155 行）與 `llama_dev`（188 行）是兩份各自的實作，差在 RoPE、RMSNorm、SwiGLU，不能用旗標切換，所以它們是家族而不是設定。訓練迴圈、資料管線與評估留在 `Generation/core/`，因為 engine 與架構正交：兩個 pretrained 走 HF Trainer，兩個 scratch 走自己的迴圈。
- `serve_local.py` 留在 `experiments/`，因為它直接載入訓練 run；`app/` 不引用實驗的程式。
