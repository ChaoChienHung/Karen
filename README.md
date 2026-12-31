# Karen

This repository is a personal LLM lab. It supports both pretrained fine‑tuning (HuggingFace + LoRA) and scratch mini‑models (GPT2/Llama) under a unified training entrypoint, sharing the same dataset pipeline, plus a React dashboard (`app/web/`) for interactive comparison against local checkpoints.

## Quick start

Python commands in this README run from `experiments/`, and paths such as `Generation/`, `runs/`, `evaluation/`, and `scripts/` are relative to it.

1. Install Python 3.8+ and run `pip install -r requirements.txt` (details in [Setup & Usage](#-setup--usage)).
2. Download data: `python scripts/download/download_dolly.py --dataset_name databricks/databricks-dolly-15k`.
3. Train: `python -m Generation.<家族>.<變體>.train --arch gpt2 --engine trainer`.
4. Evaluate: `python -m Generation.core.eval --run_dir runs/<run_name>` and inspect `runs/<run_name>/eval/`.

## 🚀 Highlights

- Pretrained path: HuggingFace `from_pretrained` + LoRA (optionally 8-bit).  
- Scratch path: mini GPT2/Llama implemented in PyTorch, trainable with Trainer or a custom loop.  
- Single training entry: `python -m Generation.<家族>.<變體>.train` with `--arch/--engine` switching.  
- Same dataset pipeline shared across architectures.  
- Wandb is optional (off by default).
- Every run is traceable under `runs/<run_name>/` (args/env/logs/metrics/checkpoints).
- Evaluation tiers and metric semantics: see [docs/specs/runs-and-metrics-spec.md](docs/specs/runs-and-metrics-spec.md); research insights: see [INSIGHT.md](INSIGHT.md).

## Terminology

Shared vocabulary for humans and agents (exact definitions live in [docs/specs/](docs/specs/)):

- **Run**: one training invocation; everything it produces lives under `runs/<run_name>/`, the single traceability root.
- **Job**: the train/eval unit in `Generation/`'s Jobs abstraction; a train job mirrors to `Generation/jobs/<job_name>/`, an eval job to `Generation/core/eval/results/<eval_job_name>/` (see `Generation/docs/jobs.md`).
- **Arch / Engine**: `--arch` picks a model architecture (pretrained HF or scratch); `--engine` picks `trainer` (HF Trainer) or `loop` (custom PyTorch loop).
- **Scratch model**: a mini GPT2/Llama built in PyTorch (`gpt2-dev`, `llama-dev`), as opposed to a pretrained HF model.
- **Tier 0–3**: evaluation levels — smoke generations, masked loss/ppl, offline instruction-follow tests (all in `Generation.core.eval`), and external benchmarks / LLM-as-a-judge (`scripts/bench/`).
- **SSOT**: single source of truth — `metrics.jsonl` for run metrics, `evaluation/` for offline eval sets and benchmark artifacts.

## 🧩 Models (Architectures)

| `--arch` | Type | Size / Default config | Default tokenizer | Notes |
|---|---|---|---|---|
| `Llama-2-7b` | Pretrained (HF) | 7B | from `model_name_or_path` | LoRA + optional 8-bit supported (requires model access + extra deps) |
| `gpt2` | Pretrained (HF) | ~124M | `gpt2` | Good small baseline; supports LoRA if PEFT is installed |
| `gpt2-dev` | Scratch (PyTorch) | `n_layer=8, n_embd=512, n_head=8` | `gpt2` | Fast iterations; useful for pipeline / ablation experiments |
| `llama-dev` | Scratch (PyTorch) | `layers=8, hidden=512, heads=8` | `meta-llama/Llama-2-7b-hf` | Llama-style toy model for architecture experiments |

## Repository Map

```text
Karen/
├── app/                       # What people use
│   ├── core/                  # Pipeline runner, shared by features
│   ├── Chat/                  # Answer a prompt (no pipeline chosen yet)
│   ├── web/                   # React/Vite/Express dashboard (ModelHub, Leaderboard, Articles, Sandbox)
│   └── cli.py                 # Run a feature on a JSON request
├── experiments/               # Train and compare models; run Python commands from here
│   ├── Generation/            # The module under study: GPT2/ and Llama/, each with pretrained/ and
│   │                          #   scratch/ variants; core/ holds the training loop, dataset, engines,
│   │                          #   evaluation and rewards; docs/ (contracts), data/ (git-ignored)
│   ├── runs/                  # Run outputs and traceability root (git-ignored)
│   ├── checkpoints/           # Local weights and tokenizer caches (git-ignored except `.gitkeep`)
│   ├── evaluation/            # Offline eval sets, benchmark answers, judge outputs, logs (tracked)
│   ├── scripts/               # download/, bench/ (Tier 3 recipes), train/ (Slurm templates), serve_local.py
│   ├── Pipeline/              # Whole chains, once an answer takes more than one step
│   └── core/                  # Tools for comparing pipelines
├── artifacts/                 # Small result tables and their descriptions; no weights, data or caches
├── docs/                      # specs/, rules/, workflows/, templates/, design/, miscellaneous/, agents/
│   ├── agents/                # Portable agent pack: guardrails, failure log, Evals, workflows
│   └── README.md              # docs/ classification, placement rules, and feature navigation
├── skills/                    # Portable agent skills (repo-specific procedures live in docs/workflows/)
│
├── AGENTS.md                  # Root agent instructions and repo-wide invariants
├── HANDOFF.md                 # Latest stopping point for agent handoff
├── TODO.md                    # Unfinished and long-term tasks
├── REVIEW.md                  # Completed work awaiting human review
├── INSIGHT.md                 # Research insights, experiment facts, failure analyses, hypotheses
├── requirements.txt           # Python dependencies
└── README.md                  # Project entry point and everyday workflow
```

## Everyday workflow

1. Download or prepare a dataset → pass it with `--dataset_path`.
2. Train → `python -m Generation.<家族>.<變體>.train ... --run_name <name>`.
3. Evaluate → `python -m Generation.core.eval --run_dir runs/<name>`.
4. For inference or deployment → merge LoRA or use the output weights directly; optionally stream them into the dashboard Sandbox.

### Common commands

```bash
python -m Generation.<家族>.<變體>.train --help                                   # All training flags
python -m Generation.<家族>.<變體>.train --arch gpt2-dev --engine trainer         # Fast scratch-model iteration
python -m Generation.core.eval --run_dir runs/<run_name>                 # Tier 0/1/2 evaluation
python -m Generation.core.tools.merge_lora --adapter_dir <adapter> --output_dir checkpoints/merged
python scripts/serve_local.py --mock                         # Local SSE runner for the Sandbox
cd ../app/web && npm run dev                                   # Dashboard at http://localhost:3000
```

For full procedures (adding an arch/engine/dataset/metric, Sandbox wiring), see [docs/workflows/train-eval-workflow.md](docs/workflows/train-eval-workflow.md).

## 🔧 Setup & Usage

### Prerequisites

- Python 3.8+ (or compatible version).  
- GPUs with sufficient memory (fine‑tuning LLaMA‑2‑7B typically requires > 20 GB VRAM per GPU, depending on batch size).  
- Access to the base model weights for LLaMA‑2‑7B from Meta (ensure you comply with licensing).  
- The Dolly‑15K dataset (via HuggingFace or Databricks).  

### Installation

1. Clone the repository and navigate into it:
   ```bash
   git clone https://github.com/ChaoChienHung/Karen.git
   cd Karen
   ```

2. Create and activate a Python virtual environment (`venv`):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Upgrade pip and install the core dependencies:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. *(Optional)* If you plan to fine-tune or evaluate the **LLaMA-2-7B** model (which requires additional PEFT, quantization, and evaluation packages), install the model-specific requirements:
   ```bash
   pip install -r experiments/Generation/Llama/pretrained/requirements.txt
   ```
### Configuration

Most settings are passed via CLI flags. The recommended interface is `python -m Generation.<家族>.<變體>.train --help`.

### Running Training

Download dataset to local disk:
```bash
python scripts/download/download_dolly.py --dataset_name databricks/databricks-dolly-15k
```

Use local dataset (optional):
```bash
python -m Generation.<家族>.<變體>.train --dataset_path Generation/data/raw_data/dolly
```

Pretrained LLaMA (default):
```bash
python -m Generation.<家族>.<變體>.train --arch Llama-2-7b --engine trainer
```

Pretrained GPT2:
```bash
python -m Generation.<家族>.<變體>.train --arch gpt2 --engine trainer
```

Dev GPT2 (from scratch):
```bash
python -m Generation.<家族>.<變體>.train --arch gpt2-dev --engine trainer --scratch_d_model 256 --scratch_n_layer 6 --scratch_n_head 8
```

Dev Llama (from scratch):
```bash
python -m Generation.<家族>.<變體>.train --arch llama-dev --engine loop --scratch_d_model 256 --scratch_n_layer 6 --scratch_n_head 8
```

Multi‑GPU (DDP, Trainer):
```bash
torchrun --nproc_per_node 2 -m Generation.<家族>.<變體>.train --arch Llama-2-7b --engine trainer
```

### Outputs / Checkpoints

By default, training outputs are written under `runs/` (override with `--output_dir`, and control folder name with `--run_name`).

- Common run artifacts (both engines)
  - Run config: `runs/<run_name>/args.json`
  - Environment snapshot: `runs/<run_name>/env.json`
  - Logs: `runs/<run_name>/train.rank<RANK>.log` (DDP will write one per rank; rank 0 also prints to stdout)
  - Metrics stream: `runs/<run_name>/metrics.jsonl`
- Trainer engine (`--engine trainer`)
  - Checkpoints: `runs/<run_name>/checkpoint-*`
  - Final weights:
    - LoRA: `runs/<run_name>/adapter/`
    - Non‑LoRA: `runs/<run_name>/model/`
  - Tokenizer: `runs/<run_name>/`
- Custom loop (`--engine loop`)
  - Final weights: `runs/<run_name>/model/`
  - Tokenizer: `runs/<run_name>/`

### Wandb

Wandb is optional and off by default. Enable it with either:

```bash
python -m Generation.<家族>.<變體>.train ... --wandb --wandb_project llm-lab
```

or:

```bash
WANDB_ENABLED=1 python -m Generation.<家族>.<變體>.train ...
```

Login / Auth:

```bash
wandb login
```

If you are running on a cluster/non-interactive environment, you can also set the API key via environment variable:

```bash
export WANDB_API_KEY=...
```

Do not commit API keys into this repository.

### Running Evaluation

Evaluate a training run directory:
```bash
python -m Generation.core.eval --run_dir runs/<run_name>
```

Outputs:
- Metrics: `runs/<run_name>/eval/metrics.json`
- Per-example format eval: `runs/<run_name>/eval/instruction_eval.jsonl`
- Per-example exact match eval: `runs/<run_name>/eval/exact_match_eval.jsonl`
- Smoke generations: `runs/<run_name>/eval/smoke_generations.jsonl`
### After Training

You can merge the LoRA weights into the base model for inference using:
```bash
python -m Generation.core.tools.merge_lora --adapter_dir <path-to-adapter> --output_dir checkpoints/merged
```

Then use the merged model for inference or deployment.

### Running on a GPU Cluster (Optional / Slurm)

For larger experiments, you can execute training and evaluations on a GPU cluster (e.g. using Slurm and DDP). We provide templates inside `scripts/train/` based on the [slurm-cluster skill](skills/slurm-cluster/SKILL.md).

#### 1. Interactive Resource Allocation & Debugging (`srun` / `salloc`)
You can use `salloc` to allocate resources and then run your script, or execute `run_srun.sh` directly for foreground/interactive jobs. Run these from the repository root:
```bash
# Method 1: Foreground execution (requests resources and runs python directly)
./experiments/scripts/train/run_srun.sh

# Method 2: Interactive shell allocation
salloc -N1 -n1 --gres=gpu:1 -c 8 --mem=32G -p gpu -t 01:00:00 bash
# Inside the allocated shell:
source venv/bin/activate && cd experiments
python -m Generation.<家族>.<變體>.train --arch Llama-2-7b --engine trainer --run_name llama_interactive_run
exit
```
See `scripts/train/run_srun.sh` for details on modifying GPU counts or changing hyperparameters.

#### 2. Submitting Batch Jobs (`sbatch`)
To submit a non-interactive background training job to the queue, use:
```bash
sbatch experiments/scripts/train/submit_sbatch.sh
```
See `scripts/train/submit_sbatch.sh` for inline guidelines on:
- How to request multi-GPU DDP training (switching to `torchrun`).
- How to tweak hardware configuration like CPU cores (`--cpus-per-task`) and memory (`--mem`).

#### 3. Job Profiling using HDF5
To collect fine-grained hardware metrics (energy, memory, interconnects) during cluster execution, you can pass profiling flags to `srun` or configure your job profile:
```bash
# Profile all task metrics and sample every 10 seconds
srun --profile=all --acctg-freq task=10 ./my_program
```
Once the job completes, combine the profiling step files into a single HDF5 file:
```bash
sh5util -j $SLURM_JOB_ID
```

## 📊 Results & Benchmarking

Evaluation tiers are specified in [docs/specs/runs-and-metrics-spec.md](docs/specs/runs-and-metrics-spec.md); research results and hypotheses are tracked in [INSIGHT.md](INSIGHT.md), with supporting notes in `docs/miscellaneous/research-notes/`. Use [docs/templates/experiment-log-templates.md](docs/templates/experiment-log-templates.md) for new experiment logs.

External benchmarks (Tier 3) are run via external tools and saved under `evaluation/` for traceability:

- Recipes: `scripts/bench/`
- Model answers: `evaluation/results/model_answers/<run_name>/`
- Judge outputs: `evaluation/results/judge/<judge_name>/`
- Logs: `evaluation/logs/`

## 🖥️ Web Dashboard & Interactive Sandbox (`app/web/`)

Karen includes a modern React + Vite + Tailwind dashboard with:
- **ModelHub**: Explore models, architecture specs, and strengths/weaknesses.
- **Leaderboard**: Side-by-side benchmark score rankings across MMLU, HumanEval, MATH, and GPQA.
- **Articles**: Technical deep dives on LLM scaling, architecture trade-offs, and fine-tuning.
- **Interactive Sandbox**: Multi-model split-view playground with real-time SSE streaming. Compare cloud models (Gemini, Claude, GPT-4o, DeepSeek) with your local Karen trained checkpoints!

### Quick Start (Web Dashboard)

```bash
cd app/web                    # from the repository root
npm install

# (Optional) If you want to use Gemini API comparisons in Sandbox:
# cp .env.example .env.local and add GEMINI_API_KEY=...

# Start dev server (Express + Vite)
npm run dev
# The dashboard opens at http://localhost:3000
```

### Connecting Local Karen Checkpoints to Sandbox

You can stream generations from your local Karen training runs (`runs/<run_name>/`) or baseline architectures directly into the Sandbox:

```bash
# 1. Start the local streaming runner (FastAPI SSE on port 8000)
python scripts/serve_local.py --run_dir runs/<run_name>

# Or start in simulation/demo mode without weights:
python scripts/serve_local.py --mock

# 2. In the Sandbox, select "Karen Llama-2-7B (LoRA/SFT)" or "Karen GPT-2 Dev (Scratch)"
# The Express server automatically proxies the SSE stream to your local Python runner!
```

## Documentation ownership

This is the only full map of which file owns what; other files link here in one line instead of copying it. `docs/` internal classification lives in [docs/README.md](docs/README.md).

- **Project and documentation entry points**
  - `README.md`: Shared entry point (quick start, terminology, repository map, everyday workflow, usage, this map).
  - [docs/README.md](docs/README.md): `docs/` classification, placement rules, and feature-to-doc navigation.
  - [skills/README.md](skills/README.md): Portable skills index; each `SKILL.md` holds its own procedure.
  - Subsystem READMEs: [experiments/README.md](experiments/README.md), [app/README.md](app/README.md), [scripts/bench/README.md](experiments/scripts/bench/README.md) (Tier 3 recipes), [app/web/README.md](app/web/README.md) and [app/web/LOCAL_MODEL_SCALING.md](app/web/LOCAL_MODEL_SCALING.md) (dashboard and local-model integration).

- **Agent guidance and detailed docs**
  - `AGENTS.md`: Agent essentials, repo-wide invariants, and entry points.
  - Subsystem contracts: `docs/rules/*-rules.md` and `Generation/docs/` (`jobs.md` Jobs layout, `data.md` preprocessing contract, `plan.md` research plan).
  - `docs/agents/`: Portable agent pack (guardrails, provenance, Evals, workflows).
  - `docs/specs/`, `docs/rules/`, `docs/workflows/`, `docs/templates/`, `docs/design/`: Exact specs, must-follow rules, step-by-step procedures, fill-in templates, and design rationale.
  - `docs/miscellaneous/research-notes/`: Research handbooks and empirical records cited by `INSIGHT.md`.

- **Research and work tracking**
  - `INSIGHT.md`: Research insights, experiment facts, failure analyses, and hypothesis status.
  - `HANDOFF.md`: Latest stopping point.
  - `TODO.md`: Unfinished and long-term tasks.
  - `REVIEW.md`: Completed work awaiting human review.

---

## 🧠 Why This Matters

Fine‐tuning large language models from scratch is expensive. Using PEFT approaches like LoRA enables:

- Much smaller number of trainable parameters (faster training, less memory).  
- Retaining the majority of the base model while adapting to a new dataset (like Dolly‑15K).  
- A practical workflow to bring base‑model capabilities into a more specialized setting with fewer resources.

---

## ✅ Contribution & Usage Notes

- This is a **practice** project: meant for experimentation / learning.  
- If you adapt or extend this work, please ensure license compliance for LLaMA‑2 and Dolly‑15K.  
- Contributions, issues, enhancements welcome (e.g., alternative datasets, hyperparameter tuning, inference pipelines).  
- For deployment, further steps may be needed (quantization, optimization, serving infrastructure).

---

## 📚 References

- Meta’s LLaMA‑2 model (7B variant) – check licensing.  
- Databricks Dolly‑15K dataset.  
- PEFT / LoRA methods for efficient fine‑tuning.  
- Benchmarks: AlpacaEval2, MT‑Bench.

---

## 📄 License

Project software is licensed under the [PolyForm Noncommercial License 1.0.0](LICENSE). Third-party models and datasets retain their own licenses.  
If no license file included, consider adding one to clarify usage rights.

---

Thank you for exploring this repository! If you have questions or suggestions, feel free to open an issue or pull request.
# Karen
