# Structured Concept Records (SCR) — pilot

Technical report and pilot experiments for replacing token-level scratchpads
with a typed, lossless concept-record interface.

## Deliverables

- `main.pdf` — NeurIPS 2026-style technical report (10 pages).
- `main.tex` + `neurips_2026.sty` — report source.
- `results/summary.json` — consolidated metrics.
- `results/*.json` — raw metrics and predictions.
- `scripts/` — SCR tagger, data preparation, LoRA training, evaluation.
- `data/` — generated train/test JSONL files.
- `models/` — LoRA adapters for all five trained variants (see
  `models/README.md` for the manifest).

## Weights

The base model is `Qwen/Qwen2.5-0.5B-Instruct`; the project stores LoRA
adapters rather than duplicating the base weights.

| Adapter | Purpose |
|---|---|
| `models/gsm_lora/` | SCR chain-of-thought on GSM8K |
| `models/gsm_plain_lora/` | plain token-level GSM8K CoT baseline |
| `models/ae_lora/` | round-trip sentence ↔ SCR autoencoder |
| `models/interrupt_lora/` | synthetic inserted-input continuation |
| `models/gsm_plain_lora_test/` | 200-example timing smoke test |

Each adapter directory contains `adapter_config.json`,
`adapter_model.safetensors`, and the tokenizer files. Load with PEFT after
instantiating the base model and resizing to the adapter tokenizer vocabulary.
The large `adapter_model.safetensors` files are intentionally excluded from the
Git history (GitHub's per-file limit) and are distributed as GitHub Release
assets; the configs, tokenizers, data, scripts, report, and metrics are in the
repository.

Weight archives: [SCR pilot v0.1](https://github.com/willejiang/SCR/releases/tag/v0.1-pilot)

## Key pilot results

Model: Qwen2.5-0.5B-Instruct with LoRA. The round-trip and GSM8K pilots were
run on an A100-40GB; the interruption pilot was run on a Colab G4 (RTX PRO 6000
Blackwell, 102GB) in the browser notebook `Untitled11.ipynb`.

| Task | Result |
|---|---|
| Sentence -> SCR (200 WikiText sentences) | 86.5% sentence-yield exact; 22.0% fully tagged exact; 74.0% balanced tags |
| SCR -> sentence | 91.5% exact; sentence BLEU 0.994 |
| GSM8K plain CoT baseline (298 test) | 30.9% exact answer; 78.6 generated tokens |
| GSM8K SCR CoT (298 test) | 30.2% exact answer; 99.0% parseable; 61.4% balanced tags; 114.9 generated tokens |
| Synthetic interruption (100 inserted / 100 none) | 99.0% / 100% answer accuracy; 100% balanced tags |

Training times in the pilot: round-trip 500 steps in about 8 minutes (A100-40GB);
GSM8K SCR 374 steps in about 12 minutes (A100-40GB); synthetic interruption 250
steps in about 51 seconds (G4 102GB).

## Interpretation

The format is learnable and lossless in principle. The main positive signal is
that SCR chain-of-thought preserves GSM8K accuracy relative to a plain CoT
baseline at the same model size, and that an inserted instruction can be
followed by a valid continuation. The main negative signals are tag cost (about
36 extra generated tokens per GSM8K example) and imperfect tag balance (61.4%
on GSM8K). The interruption task is synthetic and near-saturated, so it is only
a feasibility check of the interface, not evidence of better reasoning.

## Reproduce

SCR tagger generation:

```bash
python scripts/prepare_data.py
python scripts/prepare_plain.py
python scripts/prepare_interrupt_manual.py
```

LoRA training (paths are Linux/Colab paths; see `train_lora_task.py`):

```bash
TASK=ae EPOCHS=2 MAX_LEN=512 BATCH_SIZE=4 GRAD_ACCUM=4 \
  python scripts/train_lora_task.py
TASK=gsm EPOCHS=2 MAX_LEN=768 BATCH_SIZE=2 GRAD_ACCUM=8 \
  python scripts/train_lora_task.py
TASK=interrupt EPOCHS=2 MAX_LEN=512 BATCH_SIZE=8 GRAD_ACCUM=2 \
  python scripts/train_lora_task.py
```

Evaluations:

```bash
MODE=finetuned python scripts/eval_autoencoder.py
MODE=scr MAX_NEW=160 BATCH=8 python scripts/eval_gsm.py
MODE=plain MAX_NEW=160 BATCH=8 python scripts/eval_gsm.py
MODE=all MAX_NEW=300 BATCH=8 python scripts/eval_interrupt.py
```

## Colab notebook note

The notebook `Untitled11.ipynb` has a G4 runtime. Its `/content` contains the
script/data bundle from this project, the trained SCR
(`/content/scr_models/interrupt_lora`) interruption adapter, and the evaluation
outputs under `/content/scr_results/`. The GPU runtime is released by
`from google.colab import runtime; runtime.unassign()` when no longer needed.

## Caveats

- The SCR tagger is a dependency-parse-derived first instantiation; it is
  English-specific, syntactic, and not a learned semantic code.
- The format is lossless but not compressed; tags add tokens.
- The interruption model was trained on a synthetic operation-tracking task and
  its training loss is near zero; this is not a general reasoning result.
- The 0.5B model is small; GSM8K accuracy should be read as a feasibility
  signal only.
