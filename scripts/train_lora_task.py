import gc
import json
import math
import os
import random
import time

import numpy as np
import torch
from torch.utils.data import DataLoader, Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model

from scr_format import SPECIAL_TOKENS

TASK = os.environ.get("TASK", "ae")
EPOCHS = int(os.environ.get("EPOCHS", "2"))
MAX_LEN = int(os.environ.get("MAX_LEN", "512" if TASK == "ae" else "768"))
BATCH_SIZE = int(os.environ.get("BATCH_SIZE", "4" if TASK == "ae" else "2"))
GRAD_ACCUM = int(os.environ.get("GRAD_ACCUM", "4" if TASK == "ae" else "8"))
LR = float(os.environ.get("LR", "1e-4"))
SEED = int(os.environ.get("SEED", "42"))
MODEL_NAME = os.environ.get("MODEL_NAME", "Qwen/Qwen2.5-0.5B-Instruct")
LIMIT = int(os.environ.get("LIMIT", "0"))
USE_TAGS = os.environ.get("USE_TAGS", "1") != "0"

DATA = {
    "ae": ("/content/scr_data/autoencoder_train.jsonl", "/content/scr_data/autoencoder_val.jsonl"),
    "gsm": ("/content/scr_data/gsm8k_train.jsonl", "/content/scr_data/gsm8k_test.jsonl"),
    "gsm_plain": ("/content/scr_data/gsm8k_plain_train.jsonl", "/content/scr_data/gsm8k_plain_test.jsonl"),
    "interrupt": ("/content/scr_data/interrupt_train.jsonl", "/content/scr_data/interrupt_test.jsonl"),
}[TASK]
if os.environ.get("TRAIN_FILE"):
    DATA = (os.environ["TRAIN_FILE"], os.environ["VAL_FILE"])
OUT_DIR = os.environ.get("OUT_DIR", f"/content/scr_models/{TASK}_lora")
RESULTS = os.environ.get("RESULTS", f"/content/scr_results/{TASK}_train.json")
os.makedirs(os.path.dirname(RESULTS), exist_ok=True)

random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

DEFAULT_SYSTEM = (
    "You are a careful linguistic reasoner. You write and read Structured "
    "Concept Records (SCR), a lossless typed markup of sentences, and reason "
    "in SCR chains."
)
if TASK == "interrupt":
    DEFAULT_SYSTEM = (
        "You are a careful arithmetic reasoner. You write and read Structured "
        "Concept Records (SCR), a lossless typed markup of sentences, and "
        "reason in SCR chains."
    )
SYSTEM = os.environ.get("SYSTEM", DEFAULT_SYSTEM)


class SFTDataset(Dataset):
    def __init__(self, path, tokenizer, max_len):
        self.rows = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                self.rows.append(r)
                if LIMIT and len(self.rows) >= LIMIT:
                    break
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, idx):
        r = self.rows[idx]
        messages = [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": r["prompt"]},
        ]
        prompt = self.tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        prompt_ids = self.tokenizer(prompt, add_special_tokens=False).input_ids
        target_ids = self.tokenizer(r["target"], add_special_tokens=False).input_ids
        target_ids = target_ids + [self.tokenizer.eos_token_id]
        input_ids = prompt_ids + target_ids
        labels = [-100] * len(prompt_ids) + target_ids
        if len(input_ids) > self.max_len:
            input_ids = input_ids[-self.max_len:]
            labels = labels[-self.max_len:]
        return {
            "input_ids": torch.tensor(input_ids, dtype=torch.long),
            "labels": torch.tensor(labels, dtype=torch.long),
        }


def collate(batch, pad_id):
    max_len = max(len(x["input_ids"]) for x in batch)
    input_ids = torch.full((len(batch), max_len), pad_id, dtype=torch.long)
    labels = torch.full((len(batch), max_len), -100, dtype=torch.long)
    attention = torch.zeros((len(batch), max_len), dtype=torch.long)
    for i, x in enumerate(batch):
        n = len(x["input_ids"])
        input_ids[i, :n] = x["input_ids"]
        labels[i, :n] = x["labels"]
        attention[i, :n] = 1
    return {"input_ids": input_ids, "labels": labels, "attention_mask": attention}


def main():
    print("TASK", TASK, "DATA", DATA, "MAX_LEN", MAX_LEN, "BATCH", BATCH_SIZE, "ACC", GRAD_ACCUM, flush=True)
    tok = AutoTokenizer.from_pretrained(MODEL_NAME, use_fast=True)
    if USE_TAGS:
        tok.add_special_tokens({"additional_special_tokens": SPECIAL_TOKENS})
    tok.pad_token = tok.eos_token
    tok.padding_side = "right"
    print("vocab", len(tok), flush=True)

    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, dtype=torch.bfloat16, device_map="auto")
    if USE_TAGS:
        model.resize_token_embeddings(len(tok))
    model.config.use_cache = False
    cfg = LoraConfig(
        r=16,
        lora_alpha=32,
        lora_dropout=0.05,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
        modules_to_save=["embed_tokens", "lm_head"] if USE_TAGS else None,
        task_type="CAUSAL_LM",
    )
    model = get_peft_model(model, cfg)
    model.print_trainable_parameters()

    train_ds = SFTDataset(DATA[0], tok, MAX_LEN)
    val_ds = SFTDataset(DATA[1], tok, MAX_LEN)
    print("train", len(train_ds), "val", len(val_ds), flush=True)

    dl = DataLoader(
        train_ds, batch_size=BATCH_SIZE, shuffle=True,
        collate_fn=lambda b: collate(b, tok.pad_token_id),
    )
    steps_per_epoch = math.ceil(len(dl) / GRAD_ACCUM)
    total_steps = steps_per_epoch * EPOCHS
    warmup = max(1, int(total_steps * 0.03))
    opt = torch.optim.AdamW(filter(lambda p: p.requires_grad, model.parameters()), lr=LR, weight_decay=0.0)
    scheduler = torch.optim.lr_scheduler.LambdaLR(
        opt,
        lambda step: (
            (step + 1) / warmup if step < warmup
            else max(0.0, 0.5 * (1.0 + math.cos(math.pi * (step - warmup) / max(1, total_steps - warmup))))
        ),
    )

    step = 0
    t0 = time.time()
    history = []
    model.train()
    for epoch in range(EPOCHS):
        opt.zero_grad()
        for i, batch in enumerate(dl):
            batch = {k: v.to("cuda") for k, v in batch.items()}
            with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                out = model(**batch)
                loss = out.loss / GRAD_ACCUM
            loss.backward()
            if (i + 1) % GRAD_ACCUM == 0 or (i + 1) == len(dl):
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
                scheduler.step()
                opt.zero_grad()
                step += 1
                if step % 20 == 0 or step == total_steps:
                    elapsed = time.time() - t0
                    rec = {
                        "step": step,
                        "epoch": epoch + 1,
                        "loss": round(float(loss.detach()) * GRAD_ACCUM, 4),
                        "lr": round(float(scheduler.get_last_lr()[0]), 6),
                        "elapsed_s": round(elapsed, 1),
                        "steps_per_s": round(step / max(elapsed, 1e-6), 3),
                    }
                    history.append(rec)
                    print(json.dumps(rec), flush=True)
                    if step % 100 == 0:
                        os.makedirs(OUT_DIR, exist_ok=True)
                        model.save_pretrained(OUT_DIR)
                        tok.save_pretrained(OUT_DIR)
        os.makedirs(OUT_DIR, exist_ok=True)
        model.save_pretrained(OUT_DIR)
        tok.save_pretrained(OUT_DIR)
        print("saved epoch", epoch + 1, flush=True)

    elapsed = time.time() - t0
    model.save_pretrained(OUT_DIR)
    tok.save_pretrained(OUT_DIR)
    result = {
        "task": TASK,
        "model": MODEL_NAME,
        "train_examples": len(train_ds),
        "epochs": EPOCHS,
        "max_len": MAX_LEN,
        "batch_size": BATCH_SIZE,
        "grad_accum": GRAD_ACCUM,
        "lr": LR,
        "total_steps": total_steps,
        "elapsed_s": round(elapsed, 1),
        "history": history,
    }
    with open(RESULTS, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print("DONE", json.dumps(result)[:1000], flush=True)
    gc.collect()
    torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
