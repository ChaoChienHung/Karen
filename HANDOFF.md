# Handoff

## 快照（Snapshot）

- Updated: 2026-12-22. Branch: `main`.
- Stopping point: repo 已分成 `experiments/`（訓練與比較）與 `app/`（使用）。叢集上的舊 checkout 更新後，要先把 `runs/`、`checkpoints/`、`Generation/data/` 移到 `experiments/` 底下。Slurm 範本尚未實際提交過。
- Working tree: 無需保留的本地變更。以 `git status --short` 確認；本 handoff 可能已過期。

文件移動對照（2026-12-02，供尋找舊路徑）：

- `docs/doc-map.md`、`docs/readme.md` → `docs/README.md`（功能導覽）；文件分工表 → `README.md` 的 Documentation ownership
- `docs/architecture.md` → `docs/specs/architecture-spec.md`
- `docs/workflows.md` → `docs/workflows/train-eval-workflow.md`（指標語意與產物定義移到 `docs/specs/runs-and-metrics-spec.md`）
- `docs/guardrails.md` → `docs/rules/non-regression-rules.md`；`docs/checklist.md` → `docs/rules/verification-rules.md`
- `docs/dev-notes.md` → `docs/design/design-notes.md`（benchmark tiers 與 observability 定義 → `docs/specs/runs-and-metrics-spec.md`；實驗紀錄範本 → `docs/templates/experiment-log-templates.md`；文件分工規則 → `docs/rules/documentation-rules.md`）
- `docs/research-notes/` → `docs/miscellaneous/research-notes/`
- 舊 `AGENTS.md` 的角色與協同機制 → `docs/rules/collaboration-rules.md`；文檔更新模塊 → `docs/workflows/documentation-sync-workflow.md`
- `skills/cluster_skill.md` → `skills/slurm-cluster/SKILL.md`；`skills/skill.md`（Karen 用法，與 README 重複）併入 `README.md` 的 Everyday workflow
- `TODO.md` 的已完成項目 → `REVIEW.md`

## 進行中工作（In-progress work）

None.
