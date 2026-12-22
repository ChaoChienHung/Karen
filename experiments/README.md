# Experiments

Compare methods on the same cases with the same scoring. Everything is organized by what is being studied: module → family → variant. `Pipeline/` follows the same pattern, with a feature as the family and a candidate pipeline as the variant. Capitalized folders are what you study; lowercase ones are shared tools.

## How Karen fits this layout

Run every Python command from this folder. In the other docs, paths such as `Generation/`, `runs/`, `evaluation/`, `scripts/`, and `checkpoints/` are relative to it.

| Folder | Contents |
| --- | --- |
| `Generation/` | The module Karen studies: generating an answer. One family per architecture, each with a `pretrained/` and a `scratch/` variant; `core/` holds the training loop, dataset, engines and evaluation that all of them share |
| `runs/` | One folder per training run, in the layout of the [runs spec](../docs/specs/runs-and-metrics-spec.md) |
| `evaluation/` | Offline sets and external benchmark results |
| `scripts/` | Downloads, Slurm templates, benchmark recipes, and the local model server |
| `Pipeline/` | Whole chains, once an answer takes more than one step |

`Pipeline.run` judges a chain; it does not replace `Generation.core.eval`, which judges one trained model. A method that is not a training run, such as retrieval, becomes a variant as described below.

Every level has a `README.md` and an `INSIGHT.md`; families and features also have an `Experiment-log.md`.

## Variants

`<Module>/<Family>/<variant>/` holds everything about one implementation: code, `tests/`, and `runs/`.

- The family folder holds only its three documents, so variants are compared in one place.
- Variants do not import from each other. Shared code goes in `core/` or `<Module>/core/`.
- Use a new run for new settings. Copy the variant to change its behavior: once a logged result depends on it, it is frozen.
- `node.py` makes a variant callable from a pipeline. Methods without training may consist of `node.py` alone.
- Packages a variant needs go in its own `requirements.txt`.
- Each folder that contains tests needs an `__init__.py`, or test discovery skips it without warning.

## Pipelines

`Pipeline/<Feature>/<candidate>/` connects variants from several modules, to see whether the final result improves. It holds no model code and trains nothing, only `pipeline.json`, a README, and `runs/`:

```json
{
  "nodes": {
    "passages": { "use": "Retrieval/<Family>/<variant>" },
    "answer": { "use": "Generation/<Family>/<variant>", "run": "<run>", "inputs": ["passages"] }
  },
  "output": "answer"
}
```

- `use` is a variant, looked up here first and then in the app. `run` picks one of its trained runs. `inputs` are upstream nodes. Everything else is a setting.
- The candidate name `app` means the pipeline in use. It runs with only the app's nodes and models, so it measures what ships.
- Agree on one output format per module, so its variants are interchangeable.
- A node's result is reused while its code, settings, run name, upstream, request, data, and the shared code in `app/core/` stay the same. Never change the weights of an existing run; train a new one. Random nodes need a fixed `seed`.

## Runs

Variants and pipelines share one layout, so `core.compare` accepts both:

```text
runs/<run>/
├── settings.json            what this run is
├── events.log               what happened
├── train/  checkpoints/     training only; not in git
├── validation/<set>/        metrics.json, outputs.json
└── test/<set>/              same files, written once
```

Reopening a run with different settings is refused. For long training, extend `core/runs.py` with resumable checkpoints that also save the random state.

## Commands

Run these in `experiments/`.

```sh
python3 -m <Module>.<Family>.<variant>.train --run <run>
python3 -m Pipeline.run <Feature> <candidate> <set>
python3 -m Pipeline.run <Feature> <candidate> <set> --output <node>    # judge one node
python3 -m core.compare <set> <baseline run folder> <other run folder>
python3 -m unittest discover -s core -t .          # discovery from the root would import Generation/, which needs PyTorch
python3 -m unittest discover -s Pipeline -t .
```

## Datasets and scoring

`core/data.py` turns each line of `evaluation/eval_sets/<set>.jsonl` into `{"id", "group", "request", "expected"}`. These sets have no test split yet. If a corpus or catalog is too large for every request, load it in `load_context()` in `core/data.py`.

- **train** and **validation** are for building and choosing. **test** is run once per final candidate; after you change something because of its results, treat it as validation.
- A case is a prompt with one exact answer, read from `evaluation/eval_sets/<set>.jsonl`. The metric is exact match. Change it in `core/scoring.py`; nothing else knows how results are judged.
- The comparison counts cases gained and lost against the baseline, with an exact McNemar test. With few cases, "not significant" does not mean "equally good". For trained models, repeat with several seeds before claiming a gain.
