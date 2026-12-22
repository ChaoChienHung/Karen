"""A Llama written here and trained from scratch."""

from __future__ import annotations

from Generation.core.arguments import add_scratch_arguments
from Generation.core.variant import Variant

from .config import LlamaDevConfig
from .model import build_model

DEFAULTS = LlamaDevConfig()


def arguments(parser) -> None:
    add_scratch_arguments(
        parser, n_layer=DEFAULTS.num_hidden_layers, n_head=DEFAULTS.num_attention_heads, d_model=DEFAULTS.hidden_size
    )
    parser.add_argument("--scratch_ffn_mult", type=int, default=4)
    parser.add_argument("--llama_rope_theta", type=float, default=DEFAULTS.rope_theta)
    parser.add_argument("--llama_rms_norm_eps", type=float, default=DEFAULTS.rms_norm_eps)


def build(args, tokenizer):
    config = LlamaDevConfig(
        max_position_embeddings=args.max_length,
        hidden_size=args.scratch_d_model,
        intermediate_size=args.scratch_d_model * args.scratch_ffn_mult,
        num_hidden_layers=args.scratch_n_layer,
        num_attention_heads=args.scratch_n_head,
        rms_norm_eps=args.llama_rms_norm_eps,
        rope_theta=args.llama_rope_theta,
    )
    return build_model(config=config, vocab_size=len(tokenizer))


VARIANT = Variant(
    arch="llama-dev",
    module="Llama.scratch",
    tokenizer="meta-llama/Llama-2-7b-hf",
    use_fast=False,
    arguments=arguments,
    build=build,
)
