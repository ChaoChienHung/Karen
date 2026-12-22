# Llama: pretrained

公開的 `meta-llama/Llama-2-7b-hf` 權重，預設以 8-bit 量化加 LoRA 微調。

```sh
pip install -r requirements.txt
python -m Generation.Llama.pretrained.train --run_name llama2-ft-v1
```

- **設定**：`config.py` 的 `Llama2_7bConfig`。LoRA target modules 預設 `q_proj,v_proj`；
  用 `--no_lora`、`--no_quantize_8bit` 關掉。
- **檔案**：`config.py`、`model.py`、`variant.py`、`train.py`、`requirements.txt`。
