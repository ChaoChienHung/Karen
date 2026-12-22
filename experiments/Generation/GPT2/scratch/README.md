# GPT2: scratch

在 `model.py` 裡手寫的 GPT-2，從零訓練，預設走 `core/engines/loop.py` 的迴圈。

```sh
python -m Generation.GPT2.scratch.train --engine loop --run_name gpt2-dev-v1
```

- **設定**：`config.py` 的 `GPT2DevConfig`（8 層、8 heads、d_model 512），以 `--scratch_*` 覆寫。
- **檔案**：`config.py`、`model.py`（`GPT2LMHeadModel` 與 `build_model`）、`variant.py`、`train.py`。
- 存下來的 checkpoint 在 `config.json` 標記 `model_type: gpt2_dev`，評估時由
  `core/registry.py` 找回這個類別。
