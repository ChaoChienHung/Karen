# REVIEW

## 待驗收（Awaiting review）

以下項目在 2026-12-02 文件重整前已於 `TODO.md` 標記為完成，移到這裡等待作者驗收；重整時未重新驗證，證據欄只記錄可追溯的來源。

- [ ] 整合 Karen 互動式 Web Dashboard 與本機模型 SSE 串流推論服務
  - **Delivered:** `frontend/`（ModelHub、Leaderboard、Articles、Sandbox、Express 代理）與 `scripts/serve_local.py`（FastAPI SSE，支援 `--mock`）；支援本地訓練產物即時推論與評測比對
  - **Evidence:** commit `814995e`（feat: integrate interactive web dashboard and local model streaming bridge）；重整時未重跑
  - **Review focus:** `npm run lint && npm run build` 是否通過；Sandbox 選本地模型時是否正確代理到 `127.0.0.1:8000`

- [ ] 模型置信度與校準度評估模組
  - **Delivered:** `llm/eval/calibration.py`（Brier Score、ECE 與 Risk-Coverage 分析）
  - **Evidence:** 原 `TODO.md` P1 完成項；未記錄測試
  - **Review focus:** 指標定義是否需寫入 `docs/specs/runs-and-metrics-spec.md`

- [ ] 可驗證規則獎勵函數庫
  - **Delivered:** `llm/rewards/rule_rewards.py`（RLVR、DPO、GRPO 對齊之客觀判分：正確率含非對稱危害矩陣、證據引用 F1、校準度獎勵）
  - **Evidence:** 原 `TODO.md` P1 完成項；未記錄測試
  - **Review focus:** 獎勵定義與 `INSIGHT.md` 的研究假設是否一致

- [ ] 結構重構：`checkpoints/` 與 `llm/architectures/`
  - **Delivered:** 存放模型權重與快取的根目錄更名為 `checkpoints/`；模型結構代碼重組為 `llm/architectures/`（完全移除舊的 `llm/models/`）
  - **Evidence:** 原 `TODO.md` P2 完成項
  - **Review focus:** 無殘留 `llm/models/` 引用；既有 checkpoint 仍可載入

- [ ] 結構重構：`llm/` 依 `verifier/` 風格重組並建立 Jobs 抽象
  - **Delivered:** 資料整合至 `llm/data/`，新增 `llm/docs/`，建立 `llm/train/jobs/<name>/` 與 `llm/eval/results/<name>/` 的 Jobs 落地架構
  - **Evidence:** commit `4269beb`（refactor(llm): restructure llm/ with verifier paradigm and jobs abstraction）
  - **Review focus:** `runs/<run_name>/` 與 Jobs 鏡像的產物是否一致（`llm/docs/jobs.md`）

- [ ] 納入 `INSIGHT.md` 與研究實證筆記
  - **Delivered:** `INSIGHT.md` 作為研究洞見與實驗假設之標準真相來源；實證筆記現位於 `docs/miscellaneous/research-notes/`（原 `docs/research-notes/`）
  - **Evidence:** 原 `TODO.md` P2 完成項
  - **Review focus:** 研究筆記與 `INSIGHT.md` 中引用 `verifier/`、`evaluation/results/<run>/`、`../reports/`、`../agent/` 的路徑來自其他專案，目前在本 repo 內無法解析；決定保留、改寫或補上資料

- [ ] 檢查點審計工具
  - **Delivered:** `llm/tools/inspect_checkpoint.py`
  - **Evidence:** 原 `TODO.md` P2 完成項
  - **Review focus:** 用法是否需寫入 `README.md`

- [ ] 叢集排程進階強化學習範本
  - **Delivered:** `scripts/train/dpo_train.sbatch`、`scripts/train/grpo_train.sbatch`
  - **Evidence:** 原 `TODO.md` P2 完成項
  - **Review focus:** 範本參數是否與目前 `llm.train` flags 對齊

- [ ] 文件體系改採可攜文件範式（portable documentation paradigm）
  - **Delivered:** 依 Ludwigia Toolkit 範本重整根文件與 `docs/`；新增 `HANDOFF.md`、`REVIEW.md`、`docs/README.md`、`docs/agents/`、`skills/README.md`；移動對照見 `HANDOFF.md`
  - **Evidence:** 本機連結檢查（所有新增/移動文件的相對連結可解析）；commit `docs: adopt portable documentation paradigm`
  - **Review focus:** `AGENTS.md` 精簡後的約束是否完整；`README.md` 的 Documentation ownership 是否符合預期
