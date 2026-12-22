# Documentation Sync Workflow（文檔更新流程）

目標是降低協作成本：完成 feature/refactor/任何 repo 變更之後，不必每次把所有文檔全量重讀，而是以根目錄 `README.md` 的 Documentation ownership 與 [docs/README.md](../README.md) 的功能導覽作為索引，只更新「受影響」的文檔並保持一致性。文件寫作規則見 [rules/documentation-rules.md](../rules/documentation-rules.md)。

## 觸發時機

- 完成任何 repo 變更（feature/refactor/bugfix/文檔調整）後，主動評估是否要同步更新文檔
- 使用者提出「請協助更新項目的相關文檔」類需求時

## 流程

1. **變更盤點**：看此次變更影響到哪些面向（CLI/訓練輸出/評估輸出/dataset pipeline/benchmark recipe/目錄結構/檔名）。
2. **定位最小文件集合**：依 `README.md` 的 Documentation ownership 與 `docs/README.md` 的職責邊界，找出需要更新的文件；對照下方「變更類型 → 必須同步更新的文件」。
3. **優先更新高影響文件**：
   - 介面與協作契約：`AGENTS.md`、`README.md`
   - 規格、工作流與驗收：`docs/specs/`、`docs/workflows/`、`docs/rules/`
   - 設計與背景：`docs/design/design-notes.md`、`INSIGHT.md`
4. **分段交付**：允許分多輪完成，不要求一次性調整完所有文檔。
5. **索引同步**：有文檔新增/遷移/更名/職責變更時，同步更新 `docs/README.md`；資料夾責任改變時更新 `README.md` 的 Repository Map 與 Documentation ownership。
6. **工作追蹤**：更新 `HANDOFF.md`（停點）、`TODO.md`（未完成）、`REVIEW.md`（已完成待驗收）。

## 變更類型 → 必須同步更新的文件

- CLI flags/語意變更：`README.md` + [train-eval-workflow.md](train-eval-workflow.md)（必要時加 migration/替代路徑）
- 新增 arch/engine：`README.md`（Models/usage）+ [specs/architecture-spec.md](../specs/architecture-spec.md)（模組邊界）+ [rules/verification-rules.md](../rules/verification-rules.md)
- dataset pipeline 調整：`Generation/docs/data.md`（dataset contract）+ [train-eval-workflow.md](train-eval-workflow.md) + [design/design-notes.md](../design/design-notes.md)（設計取捨/實驗）
- 評估指標/tiers 調整：[specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md)（指標語意）+ [design/design-notes.md](../design/design-notes.md)（benchmark 設計理由）
- 新增 metrics 欄位：[specs/runs-and-metrics-spec.md](../specs/runs-and-metrics-spec.md) 定義語意與聚合方式

## 最小驗證

- 受影響文檔的路徑與引用連結已更新，且無殘留舊檔名/舊路徑（例如 `git grep` 舊路徑）。
- 命名與放置符合 [rules/documentation-rules.md](../rules/documentation-rules.md)。
