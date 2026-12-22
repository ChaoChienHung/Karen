"""What a variant gives Generation/core/train.py, and the helpers it needs to say it."""

from __future__ import annotations

from dataclasses import dataclass, field
import os
from typing import Any, Callable


def is_distributed() -> bool:
    return int(os.getenv("WORLD_SIZE", "1")) > 1


def local_rank() -> int:
    return int(os.getenv("LOCAL_RANK", "0"))


def is_main_process() -> bool:
    if not is_distributed():
        return True
    return int(os.getenv("RANK", "0")) == 0


def device_map() -> Any:
    """Where a pretrained model's weights go."""
    return {"": local_rank()} if is_distributed() else "auto"


def no_arguments(parser) -> None:
    return None


@dataclass(frozen=True)
class Variant:
    """One implementation. Every variant trains through the same loop, so runs stay comparable.

    `arch` is the name written into args.json and accepted by `--arch` in evaluation; keep it stable
    once a run has been recorded. `build(args, tokenizer)` returns the model to train.
    """

    arch: str
    module: str                                   # where it lives, e.g. GPT2.scratch
    tokenizer: str | None                         # default tokenizer; None follows the weights
    use_fast: bool
    build: Callable[..., Any]
    arguments: Callable[[Any], None] = no_arguments
    model_name_or_path: str | None = None         # pretrained weights it starts from, if any
