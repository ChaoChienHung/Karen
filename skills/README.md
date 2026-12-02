# Skills

可攜、自足、可在任何 repo 使用的 agent skills。每個 skill 是一個資料夾，入口為 `SKILL.md`（選配 `references/`、`scripts/`、`assets/`）。本 repo 專屬的流程不放這裡，放在 `docs/workflows/`（放置規則見 [docs/README.md](../docs/README.md)）。

| Skill | 用途 | 入口 |
| --- | --- | --- |
| `slurm-cluster` | Slurm 21.08.5 核心概念、常用指令（`sbatch`/`salloc`/`srun`/`squeue`/`sinfo`）、作業提交流程、最佳實踐與 HDF5 profiling | [slurm-cluster/SKILL.md](slurm-cluster/SKILL.md) |

Karen 的叢集作業範本（`scripts/train/*.sh`、`*.sbatch`）以 `slurm-cluster` 為基礎；Karen 本身的訓練/評估用法見根目錄 `README.md` 與 [docs/workflows/train-eval-workflow.md](../docs/workflows/train-eval-workflow.md)。
