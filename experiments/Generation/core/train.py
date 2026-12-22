"""Train one variant. Every variant runs through here, so runs stay comparable.

A variant owns its model and its own options (Generation/core/variant.py); the dataset, the engines,
the run layout and the records below are the same for all of them. Entry point: each variant's
train.py, for example `python -m Generation.GPT2.scratch.train`.
"""

from __future__ import annotations

import argparse
import logging
import os
import platform
import subprocess
import sys
from datetime import datetime

import torch
import transformers
from transformers import set_seed

from Generation.core.config import DataConfig, TrainConfig
from Generation.core.engines.loop import run_loop
from Generation.core.engines.trainer import run_trainer
from Generation.core.preprocessing.dolly import load_dolly_splits
from Generation.core.logging import append_jsonl, is_wandb_enabled, maybe_finish_wandb, maybe_init_wandb, setup_run_logging, utc_now_iso, write_json
from Generation.core.variant import Variant, is_main_process as _is_main_process, local_rank as _local_rank


def _build_arg_parser(variant: Variant) -> argparse.ArgumentParser:
    data_defaults = DataConfig()
    train_defaults = TrainConfig()

    p = argparse.ArgumentParser(prog=f"python -m Generation.{variant.module}.train")
    p.add_argument("--engine", type=str, default=train_defaults.engine, choices=["trainer", "loop"])

    p.add_argument("--model_name_or_path", type=str, default=None)
    p.add_argument("--tokenizer_name_or_path", type=str, default=None)
    p.add_argument("--dataset_name", type=str, default=data_defaults.dataset_name)
    p.add_argument("--dataset_path", type=str, default=data_defaults.dataset_path)

    p.add_argument("--max_length", type=int, default=data_defaults.max_length)
    p.add_argument("--dataset_cache_dir", type=str, default=data_defaults.dataset_cache_dir)
    p.add_argument("--tokenizer_cache_dir", type=str, default=data_defaults.tokenizer_cache_dir)
    p.add_argument("--model_cache_dir", type=str, default="checkpoints/hf_models")

    p.add_argument("--train_ratio", type=float, default=data_defaults.train_ratio)
    p.add_argument("--val_ratio", type=float, default=data_defaults.val_ratio)
    p.add_argument("--seed", type=int, default=data_defaults.seed)

    p.add_argument("--output_dir", type=str, default=train_defaults.output_dir)
    p.add_argument("--run_name", type=str, default=None)

    p.add_argument("--per_device_train_batch_size", type=int, default=train_defaults.per_device_train_batch_size)
    p.add_argument("--per_device_eval_batch_size", type=int, default=train_defaults.per_device_eval_batch_size)
    p.add_argument("--gradient_accumulation_steps", type=int, default=train_defaults.gradient_accumulation_steps)
    p.add_argument("--learning_rate", type=float, default=train_defaults.learning_rate)
    p.add_argument("--num_train_epochs", type=int, default=train_defaults.num_train_epochs)
    p.add_argument("--fp16", action="store_true", default=train_defaults.fp16)
    p.add_argument("--logging_steps", type=int, default=train_defaults.logging_steps)
    p.add_argument("--eval_steps", type=int, default=train_defaults.eval_steps)
    p.add_argument("--save_steps", type=int, default=train_defaults.save_steps)
    p.add_argument("--save_total_limit", type=int, default=train_defaults.save_total_limit)

    p.add_argument("--wandb", action="store_true", default=False)
    p.add_argument("--wandb_project", type=str, default="llm-lab")

    variant.arguments(p)

    return p
def _git_commit() -> str | None:
    try:
        out = subprocess.check_output(["git", "rev-parse", "HEAD"], stderr=subprocess.STDOUT).decode("utf-8").strip()
        return out or None
    except Exception:
        return None


def _write_run_artifacts(*, args, out_dir: str, run_name: str, is_main_process) -> None:
    os.makedirs(out_dir, exist_ok=True)
    logs_dir = os.path.join(out_dir, "logs")
    os.makedirs(logs_dir, exist_ok=True)

    rank = int(os.getenv("RANK", "0"))
    log_file = os.path.join(out_dir, f"train.rank{rank}.log")
    setup_run_logging(
        log_file,
        add_stream=is_main_process(),
    )

    logger = logging.getLogger(__name__)
    logger.info("run_name=%s out_dir=%s", run_name, out_dir)

    if not is_main_process():
        return

    # Self-contained Job tracking structure under Generation/jobs/<run_name>/
    job_dir = os.path.join("Generation", "jobs", run_name)
    os.makedirs(os.path.join(job_dir, "logs"), exist_ok=True)
    os.makedirs(os.path.join(job_dir, "runs"), exist_ok=True)

    args_payload = {**vars(args), "run_name": run_name, "out_dir": out_dir}
    write_json(os.path.join(out_dir, "args.json"), args_payload)
    write_json(os.path.join(job_dir, "args.json"), args_payload)

    env = {
        "timestamp_utc": utc_now_iso(),
        "python": sys.version,
        "platform": platform.platform(),
        "torch": torch.__version__,
        "transformers": transformers.__version__,
        "cuda_available": torch.cuda.is_available(),
        "cuda_version": torch.version.cuda,
        "cudnn_version": torch.backends.cudnn.version(),
        "world_size": int(os.getenv("WORLD_SIZE", "1")),
        "rank": int(os.getenv("RANK", "0")),
        "local_rank": int(os.getenv("LOCAL_RANK", "0")),
        "git_commit": _git_commit(),
    }
    write_json(os.path.join(out_dir, "env.json"), env)
    write_json(os.path.join(job_dir, "env.json"), env)

    start_metric = {"ts": utc_now_iso(), "event": "run_start", "run_name": run_name}
    append_jsonl(os.path.join(out_dir, "metrics.jsonl"), start_metric)
    append_jsonl(os.path.join(job_dir, "metrics.jsonl"), start_metric)


def main(variant: Variant, argv: list[str] | None = None) -> None:
    args = _build_arg_parser(variant).parse_args(argv)
    args.arch = variant.arch          # recorded in args.json, and read back by evaluation
    set_seed(args.seed)

    run_name = args.run_name or f"{args.arch}_{datetime.today().strftime('%Y-%m-%d_%H-%M-%S')}"
    out_dir = os.path.join(args.output_dir, run_name)
    _write_run_artifacts(args=args, out_dir=out_dir, run_name=run_name, is_main_process=_is_main_process)
    wandb_enabled = is_wandb_enabled(bool(args.wandb))
    maybe_init_wandb(
        wandb_enabled and _is_main_process(),
        project=args.wandb_project,
        name=run_name,
        config={**vars(args)},
    )

    tokenizer_name = args.tokenizer_name_or_path or variant.tokenizer or args.model_name_or_path \
        or variant.model_name_or_path
    if not tokenizer_name:
        raise ValueError("tokenizer_name_or_path is required")
    splits = load_dolly_splits(
        dataset_name=args.dataset_name,
        dataset_path=args.dataset_path,
        tokenizer_name_or_path=tokenizer_name,
        max_length=args.max_length,
        dataset_cache_dir=args.dataset_cache_dir,
        tokenizer_cache_dir=args.tokenizer_cache_dir,
        train_ratio=args.train_ratio,
        val_ratio=args.val_ratio,
        seed=args.seed,
        use_fast=variant.use_fast,
    )

    model = variant.build(args, splits.tokenizer)

    if args.engine == "trainer":
        run_trainer(
            args=args,
            model=model,
            splits=splits,
            wandb_enabled=wandb_enabled,
            run_name=run_name,
            is_main_process=_is_main_process,
        )
    else:
        run_loop(
            args=args,
            model=model,
            splits=splits,
            run_name=run_name,
            local_rank=_local_rank(),
            is_main_process=_is_main_process,
            wandb_enabled=wandb_enabled,
        )

    if _is_main_process():
        append_jsonl(os.path.join(out_dir, "metrics.jsonl"), {"ts": utc_now_iso(), "event": "run_end", "run_name": run_name})
    maybe_finish_wandb(wandb_enabled and _is_main_process())


