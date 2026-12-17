# Model weights

Base model: `Qwen/Qwen2.5-0.5B-Instruct` (not copied into this project; load it
from Hugging Face and attach the adapter).

All adapters use LoRA with rank 16, alpha 32, dropout 0.05.

| Directory | Status | Size | Notes |
|---|---|---:|---|
| `gsm_lora/` | present | ~1.67 GB | SCR chain-of-thought on GSM8K; includes trained tag embeddings and LM head (`modules_to_save: embed_tokens, lm_head`) |
| `gsm_plain_lora/` | present | ~35 MB | plain token-level GSM8K CoT baseline; LoRA only |
| `gsm_plain_lora_test/` | present | ~35 MB | timing/smoke-test adapter (200 examples, 1 epoch); not used for reported results |
| `ae_lora/` | present | ~1.67 GB | round-trip autoencoder adapter; retrained on the Colab A100 and downloaded |
| `interrupt_lora/` | present | ~1.67 GB | synthetic interruption adapter; retrained on the Colab A100 and downloaded |

All adapters are LoRA adapters; the base Qwen2.5-0.5B-Instruct weights are not
duplicated. Load the base model, attach the adapter with PEFT, and use the
tokenizer in the adapter directory (the tag tokens are part of its vocabulary).
The `adapter_model.safetensors` files are not tracked in Git; they are published
as GitHub Release assets of this repository to stay under GitHub's file-size
limit. The manifests and tokenizer/config files remain in Git.
The two retrained adapters can be regenerated with the scripts and data in this
project:

```bash
# AE adapter
TASK=ae EPOCHS=2 MAX_LEN=512 BATCH_SIZE=2 GRAD_ACCUM=8 \
  python scripts/train_lora_task.py

# interruption adapter
TASK=interrupt EPOCHS=2 MAX_LEN=512 BATCH_SIZE=8 GRAD_ACCUM=2 \
  python scripts/train_lora_task.py
```

Use `TRAIN_FILE`, `VAL_FILE`, `OUT_DIR`, and `RESULTS` to override the default
`/content/...` paths when running outside Colab.
