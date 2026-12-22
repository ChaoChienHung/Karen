"""Llama 2 7B as published, fine-tuned here."""

from __future__ import annotations

from Generation.core.arguments import add_lora_arguments, lora_settings
from Generation.core.variant import Variant, device_map

from .config import Llama2_7bConfig
from .model import load_model

DEFAULTS = Llama2_7bConfig()


def arguments(parser) -> None:
    add_lora_arguments(parser, DEFAULTS)


def build(args, tokenizer):
    config = Llama2_7bConfig(
        model_name_or_path=args.model_name_or_path or DEFAULTS.model_name_or_path,
        **lora_settings(args, DEFAULTS),
    )
    return load_model(config=config, tokenizer=tokenizer, cache_dir=args.model_cache_dir, device_map=device_map())


VARIANT = Variant(
    arch="Llama-2-7b",
    module="Llama.pretrained",
    tokenizer=None,
    use_fast=False,
    model_name_or_path=DEFAULTS.model_name_or_path,
    arguments=arguments,
    build=build,
)
