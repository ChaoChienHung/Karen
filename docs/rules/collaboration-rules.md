# Collaboration Rules（角色、權責與協同機制）

本專案的角色是「責任邊界」而不是「人」。同一個人可以同時扮演多個角色，但每個變更都必須能對應到至少一個 owner，避免灰色地帶。全 repo 不可退化約束見根目錄 [AGENTS.md](../../AGENTS.md)；文件分工見 [README.md](../../README.md) 的 Documentation ownership。

## 角色與權責（Roles & Ownership）

- 契約守門人（Contract Owner）
  - 維護 `AGENTS.md` 的不可退化約束與本文件的協作契約
  - 任何會影響 CLI 入口語意、`runs/` 產物布局、資料/產物治理策略的變更，必須先更新 `AGENTS.md`（與相關 `docs/rules/`）再改程式
- 訓練系統 Owner（Training Owner）
  - 維護 `python -m Generation.<家族>.<變體>.train` 行為一致性：args → 落地檔案 → 指標輸出
  - 新增/修改 engine（Trainer/loop）時，確保 run artifact 規格與 metrics 定義可對齊（見 [specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)）
- 評估系統 Owner（Evaluation Owner）
  - 維護 `python -m Generation.core.eval --run_dir ...` 的輸出格式與評估 tiers
  - 新增指標時，需明確定義其語意（例如 masked token-weighted vs batch mean）並寫入 [specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)
- 資料管線 Owner（Data Pipeline Owner）
  - 維護 dataset 介面，確保 pretrained fine-tune 與 scratch 小模型共用同一份 preprocessing contract（見 `Generation/docs/data.md`）
  - 維護 `Generation/data/preprocessed/` cache 命名與再利用策略，避免快取污染與不可重現
- Bench/產物治理 Owner（Benchmark & Assets Owner）
  - 維護 `evaluation/` 的離線測資、bench 產物、logs 的結構與可追溯性
  - 任何引入外部 judge/線上 API 的 recipe，需確保可重跑且產物能被審查（不含敏感資訊）
- 文件一致性維護者（Docs Steward）
  - 維護文件分工（`README.md` Documentation ownership）與 `docs/README.md` 導覽，避免 README/TODO/AGENTS/docs 漂移與重複

## 協同機制（Collaboration Mechanics）

- 單一真相來源（SSOT）
  - 每次訓練的本地真實來源是 `runs/<run_name>/` 下的落地檔（尤其是 `metrics.jsonl`）
  - benchmark/離線評估資產的真實來源集中在 `evaluation/`，避免散落根目錄或混入 `Generation/`
- 變更類型 → 必須同步更新的文件：見 [workflows/documentation-sync-workflow.md](../workflows/documentation-sync-workflow.md)
- 驗收語言統一
  - 以 [verification-rules.md](verification-rules.md) 作為變更驗收清單，讓 review 不依賴個人記憶
  - 以 [non-regression-rules.md](non-regression-rules.md) 補充「如何驗證」與常見踩雷點
