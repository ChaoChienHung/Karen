# Docs（功能與文件導覽）

這裡按功能指出「先讀什麼」與「實作大致在哪裡」。術語、資料夾責任與各份根文件（`AGENTS.md`、`HANDOFF.md`、`TODO.md`、`REVIEW.md`、`INSIGHT.md`）負責什麼，見根目錄 [README.md](../README.md) 的 Terminology、Repository Map 與 Documentation ownership。本頁只管 `docs/` 內部的分類與功能導覽，不是逐檔清單。不可退化約束以根目錄 `AGENTS.md` 為準。

> 以下 `Generation/`、`runs/`、`evaluation/`、`scripts/`、`checkpoints/` 都在 `experiments/` 底下，Python 指令也從那裡執行。

## 依任務查找（Find by task）

- 修改專案文件前：讀 [rules/documentation-rules.md](rules/documentation-rules.md)，並閱讀受影響文件的上下文。
- 完成涉及行為、介面、資料、工作流程或文件的變更時：依 [workflows/documentation-sync-workflow.md](workflows/documentation-sync-workflow.md) 檢查需要同步的文件。
- 修改功能或子系統前：依下方功能導覽閱讀對應契約；修改 `Generation/` 內部時另讀 `Generation/docs/`。
- 交付前驗收：[rules/verification-rules.md](rules/verification-rules.md)、[rules/non-regression-rules.md](rules/non-regression-rules.md)。
- 尋找本 repo 的操作流程：查 `workflows/`；尋找可攜的 skill：查 [skills/README.md](../skills/README.md)。

## 功能導覽（Feature navigation）

| 功能／工作範圍 | 主要資料夾 | 從這裡開始讀 |
| --- | --- | --- |
| 訓練（arch / engine / Jobs） | `Generation/core/train.py`、`Generation/core/engines/`、`Generation/<家族>/<變體>/` | [workflows/train-eval-workflow.md](workflows/train-eval-workflow.md)、[specs/architecture-spec.md](specs/architecture-spec.md)、[specs/runs-and-metrics-spec.md](specs/runs-and-metrics-spec.md)；Jobs 布局見 `Generation/docs/jobs.md`。 |
| 評估（Tier 0–2）與指標語意 | `Generation/core/eval/`、`evaluation/eval_sets/` | [specs/runs-and-metrics-spec.md](specs/runs-and-metrics-spec.md)、[workflows/train-eval-workflow.md](workflows/train-eval-workflow.md)。 |
| 外部 benchmark（Tier 3）與 judge | `scripts/bench/`、`evaluation/` | `scripts/bench/README.md`、[specs/runs-and-metrics-spec.md](specs/runs-and-metrics-spec.md)、[design/design-notes.md](design/design-notes.md)（評估資產重構理由）。 |
| 資料管線與快取 | `Generation/core/preprocessing/`、`Generation/data/`、`scripts/download/` | `Generation/docs/data.md`、[rules/non-regression-rules.md](rules/non-regression-rules.md)（快取治理）。 |
| 可驗證獎勵（RLVR / DPO / GRPO） | `Generation/core/rewards/`、`scripts/train/` | [specs/architecture-spec.md](specs/architecture-spec.md)、根目錄 `INSIGHT.md`。 |
| 叢集執行（Slurm / DDP） | `scripts/train/` | 根目錄 `README.md` 的 GPU Cluster 段落、[skills/slurm-cluster/SKILL.md](../skills/slurm-cluster/SKILL.md)。 |
| Web Dashboard 與本地推論橋接 | `app/web/`、`scripts/serve_local.py` | [workflows/train-eval-workflow.md](workflows/train-eval-workflow.md)（Sandbox）、[specs/architecture-spec.md](specs/architecture-spec.md)、[design/design-notes.md](design/design-notes.md)；`app/web/LOCAL_MODEL_SCALING.md`。 |
| 研究洞見與實驗紀錄 | repo root、`miscellaneous/research-notes/` | 根目錄 `INSIGHT.md`、[miscellaneous/research-notes/plan.md](miscellaneous/research-notes/plan.md)、[templates/experiment-log-templates.md](templates/experiment-log-templates.md)。 |
| 協作、角色與 Agent 規範 | repo root、`docs/agents/` | [rules/collaboration-rules.md](rules/collaboration-rules.md)；`docs/agents/`（[guardrails.md](agents/guardrails.md)、[provenance.md](agents/provenance.md)、[evals.md](agents/evals.md)、[workflows.md](agents/workflows.md)）。 |

## 文件分類與放置規則（Classification & placement rules）

`docs/` 依「這份文件回答什麼問題」與「讀者是否必須遵守」分類，不依作者或讀者身分分類。只建立有內容的資料夾。

| 資料夾 | 回答的問題 | 約束力 | 例子 |
| --- | --- | --- | --- |
| `specs/` | 系統精確怎麼運作：架構、產物布局、指標語意 | 描述，以它為準 | 模組邊界、runs 與 metrics |
| `rules/` | 什麼不能退化、交付前要檢查什麼 | 必須遵守 | 協作角色、不可退化護欄、驗收清單、文件規則 |
| `workflows/` | 本 repo 的一件事從頭到尾依序怎麼做 | 照步驟執行 | 訓練/評估與新增模組、文件同步 |
| `guide/` | 做判斷需要的知識：原則、影響範圍、排查要點 | 照原則判斷 | （目前沒有） |
| `templates/` | 本 repo 起稿時套用的填寫範本 | 選用，結果仍須符合契約 | 實驗紀錄範本 |
| `design/` | 為什麼這樣設計：理念、取捨、決策與演進 | 解釋，不直接約束 | 設計筆記 |
| `tech/` | 用了什麼技術、目前怎麼實作 | 描述現況 | （目前沒有） |
| `agents/` | 跨專案可攜的 Agent 護欄、驗收、工作流與踩坑紀錄 | 依各檔用途 | 唯一例外目錄，見下方說明 |
| `miscellaneous/` | 暫時不屬於以上類別的參考資料 | 不約束 | 研究手冊與實證紀錄（`research-notes/`） |
| `local/` | 只留在這台電腦的私人筆記與草稿 | 不約束；不進 Git，正式文件不連到這裡 | — |

放置判斷：

- **流程 vs 知識 vs 條件**：固定的端到端順序 → `workflows/`；判斷原則與影響範圍 → `guide/`；結果必須符合的條件 → `specs/` 或 `rules/`。workflow 與 guide 連到 spec，不抄寫定義。
- **spec vs rules**：定義只寫在 `specs/`；`rules/` 每條寫「什麼不能退化」，需要細節時連到 spec。`Generation/` 套件內部契約留在 `Generation/docs/`，因為 `Generation/` 要能作為子 repo 整包重用。
- **workflow vs skill**：分界看可攜性。可攜、可單獨觸發的任務 → `../skills/`；只在本 repo 有意義的流程 → `workflows/`。同一流程只有一個家。
- **要求 vs 由來**：要求留在 `rules/`；由來與取捨放 `design/`，以連結互指。
- **研究紀錄**：結論、假設與失敗分析寫在根目錄 `INSIGHT.md`；支撐它的長篇實證紀錄放 `miscellaneous/research-notes/`。
- **`agents/` 例外**：對應 Ludwigia Toolkit 的 `docs/agents/` 範本套組，內容跨專案通用、要能整包帶走，所以保留為獨立目錄。各檔仍對應用途：`guardrails.md` 屬規則、`workflows.md` 屬流程、`evals.md` 屬驗收、`provenance.md` 屬紀錄；與 `AGENTS.md`、`rules/` 重複者以連結代替。

## 維護方式（Maintenance）

- 只更新實際受影響的文件；不維護完整逐檔索引。
- 文件責任、任務入口或功能的主要歸屬改變時，更新本頁導覽；資料夾責任改變時，同步更新根目錄 `README.md` 的 Repository Map。
- kebab-case 檔名與類別後綴規則見 [rules/documentation-rules.md](rules/documentation-rules.md)。
