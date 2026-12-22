# Generation

Turn a prompt into an answer. This is the only module Karen studies so far; a chain with more than
one step would add others.

- **Input**: an instruction, with optional context.
- **Output**: the answer text.
- **Judged by**: loss and perplexity (Tier 1), offline instruction-following sets (Tier 2), and the
  external benchmarks in `scripts/bench/` (Tier 3). Run `python -m Generation.core.eval --run_dir runs/<run>`.

| Family | Description |
| --- | --- |
| [`GPT2/`](GPT2/README.md) | GPT-2: learned position embeddings, LayerNorm, GELU |
| [`Llama/`](Llama/README.md) | Llama: RoPE, RMSNorm, SwiGLU |

Each family has a `pretrained/` variant that fine-tunes published weights and a `scratch/` variant
written here and trained from nothing.

## What is shared, and what is not

`core/` holds everything that must stay the same for runs to be comparable: the training loop
(`train.py`), the engines, the dataset pipeline, the run layout, evaluation and rewards. A variant
owns only its model, its own settings, and a thin `train.py` that hands them to `core.train.main`.

The engine is independent of the architecture: both `pretrained/` variants use the HuggingFace
Trainer, both `scratch/` variants use the loop in `core/engines/loop.py`. That is why the engines are
shared code rather than a property of a family.

```sh
python -m Generation.GPT2.scratch.train --run_name my-run    # train one variant
python -m Generation.core.eval --run_dir runs/my-run         # judge a finished run
python3 -m unittest discover -s Generation -t .              # contracts and a forward/backward pass
```

`core/registry.py` maps an `--arch` name to the variant that owns it, so evaluation can load a
checkpoint without the variants importing each other.
