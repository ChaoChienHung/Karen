from __future__ import annotations

from typing import Any

from Generation.core.pretrained import load_pretrained

from .config import GPT2PretrainedConfig


def load_model(
    *,
    config: GPT2PretrainedConfig,
    tokenizer,
    cache_dir: str,
    device_map: Any,
):
    return load_pretrained(config=config, tokenizer=tokenizer, cache_dir=cache_dir, device_map=device_map)
