# Llama: scratch

在 `model.py` 裡手寫的 Llama，從零訓練：RoPE、RMSNorm、SwiGLU。

```sh
python -m Generation.Llama.scratch.train --engine loop --run_name llama-dev-v1
```

- **設定**：`config.py` 的 `LlamaDevConfig`（8 層、8 heads、hidden 512），以 `--scratch_*`、
  `--llama_rope_theta`、`--llama_rms_norm_eps` 覆寫。
- **檔案**：`config.py`、`model.py`（`LlamaForCausalLM` 與 `build_model`）、`variant.py`、`train.py`。
- 存下來的 checkpoint 在 `config.json` 標記 `model_type: llama_dev`。
- 2026-12-23 修正 RoPE 的角度數量（見家族的 [`INSIGHT.md`](../INSIGHT.md)）；在此之前這個變體
  無法完成一次 forward，所以沒有舊結果受影響。
