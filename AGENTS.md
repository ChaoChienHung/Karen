# AGENTS

本文件是 Karen（Python 3.8+ / PyTorch + HuggingFace Transformers + PEFT；`app/web/` 為 React 19 + Vite + Express）的 Agent 根指引與**全 repo 不可退化約束（non-regression invariants）**。術語、Repository Map、日常工作流與唯一完整的文件分工表在 `README.md`；`docs/` 的分類與功能導覽在 `docs/README.md`。

## Related

- `README.md`：術語、Repository Map、日常工作流與文件分工表。
- `docs/`：規格、契約、流程、指南與技術現況；從 `docs/README.md` 進入。
- `skills/`：可攜任務流程；依下方「文件與 Skills」的方式檢查。

## 指令（Commands）

先跑最小相關檢查；交付前或跨模組變更時跑完整檢查：

```bash
cd experiments                                      # 以下 Python 指令都在這裡執行
python3 -m unittest discover -s Generation -t .     # 變體契約與模型前向／反向
python -m Generation.GPT2.scratch.train --help      # 訓練入口與 CLI flags 仍可載入
python -m Generation.core.eval --help               # 評估入口與 CLI flags 仍可載入
python -m Generation.core.eval --run_dir runs/<run_name>   # 對既有 run 做 Tier 0/1/2 評估（端到端驗證）
python3 -m unittest discover -s core -t . && python3 -m unittest discover -s Pipeline -t .   # 鏈路工具
python3 -m unittest discover -s ../app/tests        # 鏈路執行器
cd ../app/web && npm run lint && npm run build        # 前端 type-check 與建置
```

訓練與評估目前沒有自動化單元測試或 CI（見 `TODO.md`）；請在回報中寫清楚實際跑過與沒跑過的檢查。

## 邊界（Boundaries）

### 一律要做（Always）

- **先從索引進入（無條件）**：任何非瑣碎任務開始前，先做「文件與 Skills」的兩步（`docs/README.md` 路由、`skills/` 觸發條件），並讀 `README.md`（術語、Repository Map、文件分工）。接手工作時讀 `HANDOFF.md` 並核對 `git status --short`。
- 修改某區域前，先讀 `docs/README.md` 導向的子系統契約；`Generation/` 內部契約另見 `Generation/docs/`（`jobs.md`、`data.md`）。
- 文件要整體一致：編輯任何文件時讀周邊段落，避免矛盾、重複或局部補丁。
- 完成前檢查 diff、相關指令輸出、`runs/<run_name>/` 產物與（UI 變更時）桌機與手機畫面；回報已驗證與未驗證的部分。
- **合作方式**：把自己當成平等的合作者；不同意或看到風險就直說，並講出理由。不確定的事要標明是推測，看不出目的時先問。解釋原因時從事實一步步講到結論，不跳步。
- 進行中狀態改變或已無進行中工作時更新 `HANDOFF.md`（目標 <= 2,000 tokens，上限 6 KiB UTF-8）；不要把 `TODO.md` 的 backlog 抄進去。
- 完成 repo 變更後，依 [docs/workflows/documentation-sync-workflow.md](docs/workflows/documentation-sync-workflow.md) 同步受影響文件。

### 先問（Ask first）

- 安裝新依賴、刪除資料或權重、push、部署（任務已明確授權者除外）。
- 會影響 CLI 入口語意、`runs/` 產物布局、資料/產物治理策略的變更：先更新本文件與相關 `docs/rules/`，再改程式（見 [docs/rules/collaboration-rules.md](docs/rules/collaboration-rules.md)）。
- 契約模糊或修正會跨子系統變成大重構時：回報已驗證事實與最小可行方案，再請使用者決定。

### 絕不（Never）

- 提交任何 token、API key（含 `WANDB_API_KEY`、`GEMINI_API_KEY`）、權重下載連結中的敏感參數；`app/web/.env.local` 永不進 Git。
- 另寫一套訓練迴圈或資料管線（繞過 `Generation/core/`）、新增第二套評估入口，或讓 train/eval 產物散落在 `runs/<run_name>/` 與 `evaluation/` 以外的根目錄。
- 把 `TODO.md` 或 `REVIEW.md` 中未指派的項目當成要接續的進行中工作。
- 把大型資料、權重或離線測資提交進 `Generation/`、`Generation/data/`、`checkpoints/`（只保留 `.gitkeep`），或把 `app/web/node_modules/`、`app/web/dist/` 提交進 Git。

## 文件與 Skills（Documentation & Skills）

本文件不放「任務 → 文件」的路由：路由集中在一處，才能持續增加而不讓本文件膨脹。沒有 Agent 會自動載入這兩個資料夾，所以任何非瑣碎任務開始前：

1. **`docs/`**：讀 `docs/README.md`，並打開它為這個任務指向的每份文件。新增路由時改 `docs/README.md`，不改本文件。
2. **`skills/`**：用 `grep -H '^description:' skills/*/SKILL.md` 列出觸發條件；描述中的 `Use when ...` 符合任務時，完整讀該 `SKILL.md` 並照做，依它指示打開 `references/`。新增 skill 不需要在其他地方加路由。

本 repo 專屬流程放 `docs/workflows/`；可攜、自足的流程放 `skills/`（放置規則見 `docs/README.md`）。研究洞見與假設的真相來源是根目錄 `INSIGHT.md`。

## 實驗與應用（Experiments and app）

結構與指令見 [experiments/README.md](experiments/README.md) 與 [app/README.md](app/README.md)。本 repo 文件中的 `Generation/`、`runs/`、`evaluation/`、`scripts/`、`checkpoints/` 都是相對於 `experiments/` 的路徑。

- `app/` never imports from `experiments/`. Experiments use `app/core/`, and the `app` baseline uses only the app's own nodes, so what is measured is what ships.
- `app/<Feature>/` holds exactly one `pipeline.json`. Candidates stay in `experiments/Pipeline/<Feature>/<candidate>/`.
- Everything about a variant stays in its folder. Variants never import from each other, and a variant with a logged result is frozen: copy it to change it.
- Change one node per comparison, and record the expectation before running.
- A method enters `app/` only with a clear gain on a test set that was not used for tuning. The owner decides; copy it, and leave the variant in place.
- Weights, private data, and caches never go into git. Ask before downloading models or datasets; state the source and size.
- `Pipeline.run` 評估多個步驟組成的完整流程，不取代 `Generation.core.eval`；單一模型仍只由 `Generation.core.eval` 評估。

## 全 repo 不可退化約束（Repo-wide non-regression invariants）

- **單一訓練迴圈與資料管線**：所有變體都經過 `Generation/core/`（`train.py`、`engines/`、`preprocessing/`），入口是各變體自己的 `train.py`（`python -m Generation.<家族>.<變體>.train`）。新的 engine/dataset/metric 加在 `Generation/core/`，新的做法加成新的家族或變體，不得另寫一套訓練迴圈或資料管線。
- **單一評估入口**：`python -m Generation.core.eval --run_dir runs/<run_name>`；它只看已訓練好的 run，與變體無關，所以仍然只有一份。Tier 3 外部 benchmark 以 `scripts/bench/` recipe 執行，產物集中到 `evaluation/`。
- **共享資料管線**：同一份 preprocessing contract 必須同時服務 pretrained fine-tune 與 scratch 小模型；tokenized cache 落在 `Generation/data/preprocessed/`，命名需能區分 tokenizer/max_length/seed/split，避免快取污染。
- **單一真相來源（SSOT）**：`runs/<run_name>/` 是訓練與評估的統一輸出與追溯根目錄；`metrics.jsonl` 是本地 metrics 真實來源；`evaluation/` 是離線評估集與 benchmark 產物（model answers / judge annotations / logs）的真實來源。
- **可追溯性**：每次訓練必須在 `runs/<run_name>/` 落地 `args.json`、`env.json`、`train.rank<RANK>.log`、`metrics.jsonl`；新增 metrics 欄位時必須在 [docs/specs/runs-and-metrics-spec.md](docs/specs/runs-and-metrics-spec.md) 定義語意與聚合方式。
- **wandb 可選**：預設關閉，只能以 `--wandb` 或 `WANDB_ENABLED=1` opt-in。
- **`Generation/` 的程式與資料分開**：變體與 `core/` 只放程式，大型靜態資料資產留在 `Generation/data/`；`app/web/` 是觀測與互動層，不干涉訓練/評估核心管線，本地推論經 `scripts/serve_local.py` 解耦橋接。
- **介面穩定性**：優先向後相容；可新增 CLI 參數，避免移除既有 flags 或改變其語意。必須破壞相容時，先提供替代路徑或轉換方式（例如 checkpoint 轉換腳本），並在 `README.md` 與 `docs/design/design-notes.md` 說明。
- **外部 judge / 線上 API recipe**：必須可重跑，產物可審查且不含敏感資訊；logs 含敏感資訊時先清理再納入版本控制。

完整驗收清單見 [docs/rules/verification-rules.md](docs/rules/verification-rules.md)；如何驗證與常見踩雷點見 [docs/rules/non-regression-rules.md](docs/rules/non-regression-rules.md)。

## 工程紀律與追蹤（Engineering discipline & tracking）

- **把重複錯誤變成可執行約束**：重現反覆出現的 bug 或 review 發現，盡量收緊 CLI / run artifact 邊界並加上針對性自動檢查；只有無法可靠檢查的判斷才留在文字規則。踩坑與對應護欄記錄在 [docs/agents/provenance.md](docs/agents/provenance.md)。
- **文件分工**：`README.md`（Documentation ownership）是唯一完整的文件分工表；其他地方用一句話連過去。不要重複逐檔地圖或 backlog；路由改變時更新 `docs/README.md`，只有資料夾責任改變時才更新 `README.md` 的 Repository Map。
