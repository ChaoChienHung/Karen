"""A GPT-2 written here and trained from scratch."""

from __future__ import annotations

from Generation.core.arguments import add_scratch_arguments
from Generation.core.variant import Variant

from .config import GPT2DevConfig
from .model import build_model

DEFAULTS = GPT2DevConfig()


def arguments(parser) -> None:
    add_scratch_arguments(parser, n_layer=DEFAULTS.n_layer, n_head=DEFAULTS.n_head, d_model=DEFAULTS.n_embd)


def build(args, tokenizer):
    config = GPT2DevConfig(
        n_positions=args.max_length,
        n_embd=args.scratch_d_model,
        n_layer=args.scratch_n_layer,
        n_head=args.scratch_n_head,
    )
    return build_model(config=config, vocab_size=len(tokenizer))


VARIANT = Variant(
    arch="gpt2-dev",
    module="GPT2.scratch",
    tokenizer="gpt2",
    use_fast=True,
    arguments=arguments,
    build=build,
)
