"""Where each architecture lives. Imported only when asked for, so core does not depend on the variants."""

from __future__ import annotations

import importlib

# --arch name -> the variant package under Generation/
VARIANTS: dict[str, str] = {
    "Llama-2-7b": "Llama.pretrained",
    "gpt2": "GPT2.pretrained",
    "gpt2-dev": "GPT2.scratch",
    "llama-dev": "Llama.scratch",
}

# A saved checkpoint names its architecture in config.json; these are the ones written here.
MODEL_TYPES: dict[str, tuple[str, str]] = {
    "gpt2_dev": ("GPT2.scratch", "GPT2LMHeadModel"),
    "llama_dev": ("Llama.scratch", "LlamaForCausalLM"),
}


def arches() -> list[str]:
    return list(VARIANTS)


def variant(arch: str):
    """The Variant of one architecture."""
    return importlib.import_module(f"Generation.{VARIANTS[arch]}.variant").VARIANT


def model_class(model_type: str):
    """The class that loads a checkpoint of this type, or None when transformers already knows it."""
    found = MODEL_TYPES.get(model_type)
    if not found:
        return None
    module, name = found
    return getattr(importlib.import_module(f"Generation.{module}.model"), name)


def default_tokenizer_name(arch: str, model_name_or_path: str | None) -> str:
    spec = variant(arch)
    if spec.tokenizer:
        return spec.tokenizer
    if model_name_or_path:
        return model_name_or_path
    raise ValueError("tokenizer_name_or_path is required")
