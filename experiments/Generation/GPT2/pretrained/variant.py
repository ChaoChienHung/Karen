"""GPT-2 as published, fine-tuned here."""

from __future__ import annotations

from Generation.core.arguments import add_lora_arguments, lora_settings
from Generation.core.variant import Variant, device_map

from .config import GPT2PretrainedConfig
from .model import load_model

DEFAULTS = GPT2PretrainedConfig()


def arguments(parser) -> None:
    add_lora_arguments(parser, DEFAULTS)


def build(args, tokenizer):
    config = GPT2PretrainedConfig(
        model_name_or_path=args.model_name_or_path or DEFAULTS.model_name_or_path,
        **lora_settings(args, DEFAULTS),
    )
    return load_model(config=config, tokenizer=tokenizer, cache_dir=args.model_cache_dir, device_map=device_map())


VARIANT = Variant(
    arch="gpt2",
    module="GPT2.pretrained",
    tokenizer="gpt2",
    use_fast=True,
    model_name_or_path=DEFAULTS.model_name_or_path,
    arguments=arguments,
    build=build,
)
