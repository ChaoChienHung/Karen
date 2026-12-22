# Llama

Llama 的架構：RoPE、RMSNorm、SwiGLU。

| Variant | Status | Description |
| --- | --- | --- |
| [`pretrained/`](pretrained/README.md) | Baseline | `meta-llama/Llama-2-7b-hf` 權重，預設以 8-bit 量化加 LoRA 微調。 |
| [`scratch/`](scratch/README.md) | Baseline | 依 Llama 的設計在這裡手寫，從零訓練。 |

兩個變體共用 `Generation/core/` 的訓練迴圈、資料管線與評估；這裡只放模型與它自己的設定。

研究筆記見 [`INSIGHT.md`](INSIGHT.md)，每次實驗的設定與結果見 [`Experiment-log.md`](Experiment-log.md)。
