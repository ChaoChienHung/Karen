"""Option groups more than one variant needs, so a flag means the same thing everywhere."""

from __future__ import annotations


def add_lora_arguments(parser, defaults) -> None:
    """Quantisation and LoRA, for variants that fine-tune published weights."""
    parser.add_argument("--quantize_8bit", action="store_true", default=defaults.quantize_8bit)
    parser.add_argument("--no_quantize_8bit", action="store_true", default=False)
    parser.add_argument("--use_lora", action="store_true", default=defaults.use_lora)
    parser.add_argument("--no_lora", action="store_true", default=False)
    parser.add_argument("--lora_r", type=int, default=defaults.lora_r)
    parser.add_argument("--lora_alpha", type=int, default=defaults.lora_alpha)
    parser.add_argument("--lora_dropout", type=float, default=defaults.lora_dropout)
    parser.add_argument("--lora_target_modules", type=str, default=",".join(defaults.lora_target_modules))


def add_scratch_arguments(parser, *, n_layer: int, n_head: int, d_model: int) -> None:
    """The shape of a model trained from scratch."""
    parser.add_argument("--scratch_n_layer", type=int, default=n_layer)
    parser.add_argument("--scratch_n_head", type=int, default=n_head)
    parser.add_argument("--scratch_d_model", type=int, default=d_model)


def lora_settings(args, defaults) -> dict:
    """The LoRA fields of a variant's config, read back from the parsed options."""
    return {
        "quantize_8bit": bool(args.quantize_8bit) and not bool(args.no_quantize_8bit),
        "use_lora": bool(args.use_lora) and not bool(args.no_lora),
        "lora_r": args.lora_r,
        "lora_alpha": args.lora_alpha,
        "lora_dropout": args.lora_dropout,
        "lora_target_modules": tuple(s for s in args.lora_target_modules.split(",") if s)
        or defaults.lora_target_modules,
    }
