# Documentation Rules（文件規則）

文件分工採「單一事實來源」原則，避免內容重複與漂移。唯一完整的文件分工表在根目錄 [README.md](../../README.md) 的 Documentation ownership；`docs/` 的分類與放置規則在 [docs/README.md](../README.md)。變更後的同步流程見 [workflows/documentation-sync-workflow.md](../workflows/documentation-sync-workflow.md)。

## 寫在哪裡

- 任何「必須永遠成立」的句子 → `AGENTS.md`（全 repo）或 `docs/rules/`（子系統）
- 任何「第一次使用者要怎麼跑」 → `README.md`；完整步驟 → `docs/workflows/`
- 系統精確怎麼運作（模組邊界、產物布局、指標語意）→ `docs/specs/`；`Generation/` 內部契約 → `Generation/docs/`
- 任何「為什麼這樣設計」 → `docs/design/design-notes.md`
- 研究洞見、實驗事實、失敗分析與假設 → `INSIGHT.md`；支撐它的實證紀錄 → `docs/miscellaneous/research-notes/`；新實驗紀錄用 [templates/experiment-log-templates.md](../templates/experiment-log-templates.md)
- 工作追蹤：停點 → `HANDOFF.md`；未完成 → `TODO.md`；已完成待驗收 → `REVIEW.md`
- 其他文件需要提到約束時，只連結 `AGENTS.md` 或對應 `rules/`，不要複製貼上

## 命名與結構

- 根目錄只保留 `AGENTS.md`、`README.md`、`HANDOFF.md`、`TODO.md`、`REVIEW.md`、`INSIGHT.md` 這些文件。
- `docs/` 內文件使用 kebab-case，檔名帶類別後綴（`README.md` 除外）：`specs/` 用 `-spec.md`、`rules/` 用 `-rules.md`、`workflows/` 用 `-workflow.md`、`guide/` 用 `-guide.md`、`templates/` 用 `-templates.md`、`design/` 用 `-design.md`（跨主題設計文件可用 `design-` 開頭）；`tech/`、`miscellaneous/` 不設後綴，`agents/` 跟隨 Toolkit 範本。
- 只建立有內容的資料夾；不留空骨架。
- 編輯時讀周邊段落，避免矛盾、重複或局部補丁。
