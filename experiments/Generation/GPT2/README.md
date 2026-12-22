# GPT2

GPT-2 的架構：學習得到的位置嵌入、LayerNorm、GELU。

| Variant | Status | Description |
| --- | --- | --- |
| [`pretrained/`](pretrained/README.md) | Baseline | `gpt2` 權重，以 HuggingFace Trainer 微調，可選 LoRA。 |
| [`scratch/`](scratch/README.md) | Baseline | 依 GPT-2 的設計在這裡手寫，從零訓練。 |

兩個變體共用 `Generation/core/` 的訓練迴圈、資料管線與評估；這裡只放模型與它自己的設定。

研究筆記見 [`INSIGHT.md`](INSIGHT.md)，每次實驗的設定與結果見 [`Experiment-log.md`](Experiment-log.md)。
