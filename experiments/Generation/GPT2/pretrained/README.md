# GPT2: pretrained

公開的 `gpt2` 權重，以 HuggingFace Trainer 微調。

```sh
python -m Generation.GPT2.pretrained.train --run_name gpt2-ft-v1
```

- **設定**：`config.py` 的 `GPT2PretrainedConfig`。LoRA 預設關閉；開啟時 target modules 是
  `c_attn,c_proj`，也就是 GPT-2 真正有的層。
- **檔案**：`config.py`、`model.py`（載入權重）、`variant.py`（選項與組裝）、`train.py`（入口）。
