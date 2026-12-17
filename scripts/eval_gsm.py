import json
import os
import re
import importlib
import sys

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

if "scr_format" in sys.modules:
    importlib.reload(sys.modules["scr_format"])
from scr_format import normalize_text, strip_tags, validate_tags

MODE = os.environ.get("MODE", "scr")  # scr | plain
LIMIT = int(os.environ.get("LIMIT", "0")) or None
MAX_NEW = int(os.environ.get("MAX_NEW", "350"))
BATCH = int(os.environ.get("BATCH", "8"))
MODEL_NAME = os.environ.get("BASE_MODEL", "Qwen/Qwen2.5-0.5B-Instruct")
ADAPTER = os.environ.get(
    "ADAPTER",
    "/content/scr_models/gsm_lora" if MODE == "scr" else "/content/scr_models/gsm_plain_lora",
)
TEST = os.environ.get(
    "TEST",
    "/content/scr_data/gsm8k_test.jsonl" if MODE == "scr" else "/content/scr_data/gsm8k_plain_test.jsonl",
)
OUT = os.environ.get("OUT", f"/content/scr_results/gsm_{MODE}.json")
SYSTEM = (
    "You are a careful linguistic reasoner. You write and read Structured "
    "Concept Records (SCR), a lossless typed markup of sentences, and reason "
    "in SCR chains."
)


def clean_gen(text, tok):
    for s in [tok.eos_token, tok.pad_token, "<|im_end|>", "<|endoftext|>"]:
        if s:
            text = text.replace(s, "")
    return text.strip()


def extract_answer(text):
    text = strip_tags(text)
    if "####" in text:
        tail = text.rsplit("####", 1)[1]
    else:
        tail = text
    nums = re.findall(r"-?\d[\d,]*\.?\d*", tail)
    if not nums:
        return None
    return nums[-1].replace(",", "")


def main():
    rows = [json.loads(x) for x in open(TEST, encoding="utf-8")]
    if LIMIT:
        rows = rows[:LIMIT]
    print("mode", MODE, "rows", len(rows), flush=True)
    tok = AutoTokenizer.from_pretrained(ADAPTER, use_fast=True)
    base = AutoModelForCausalLM.from_pretrained(MODEL_NAME, dtype=torch.bfloat16, device_map="auto")
    base.resize_token_embeddings(len(tok))
    model = PeftModel.from_pretrained(base, ADAPTER)
    model.eval()
    model.config.use_cache = True
    tok.pad_token = tok.eos_token
    tok.padding_side = "left"

    preds = []
    for start in range(0, len(rows), BATCH):
        batch_rows = rows[start:start + BATCH]
        prompts = []
        for r in batch_rows:
            messages = [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": r["prompt"]},
            ]
            prompts.append(tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True))
        enc = tok(prompts, return_tensors="pt", padding=True, truncation=True, max_length=768).to("cuda")
        with torch.inference_mode():
            out = model.generate(
                **enc,
                max_new_tokens=MAX_NEW,
                do_sample=False,
                num_beams=1,
                pad_token_id=tok.pad_token_id,
                eos_token_id=tok.eos_token_id,
            )
        gen_ids = out[:, enc["input_ids"].shape[1]:]
        gens = tok.batch_decode(gen_ids, skip_special_tokens=False)
        for r, gen in zip(batch_rows, gens):
            gen = clean_gen(gen, tok)
            answer = extract_answer(gen)
            gold = r["answer"].replace(",", "").strip()
            preds.append({
                "id": r["id"],
                "question": r["question"],
                "gold": gold,
                "pred_answer": answer,
                "correct": answer is not None and answer == gold,
                "valid_tags": validate_tags(gen) if MODE == "scr" else None,
                "has_tags": bool(re.search(r"</?[A-Z_]+>", gen)),
                "generated": gen,
                "generated_tokens": len(tok(gen, add_special_tokens=False).input_ids),
            })
        print("done", min(start + BATCH, len(rows)), flush=True)
    n = max(1, len(preds))
    metrics = {
        "mode": MODE,
        "n": len(preds),
        "accuracy": sum(p["correct"] for p in preds) / n,
        "parseable": sum(p["pred_answer"] is not None for p in preds) / n,
        "valid_tags": sum(bool(p["valid_tags"]) for p in preds) / n if MODE == "scr" else None,
        "avg_generated_tokens": sum(p["generated_tokens"] for p in preds) / n,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"metrics": metrics, "predictions": preds}, f, ensure_ascii=False, indent=2)
    print(json.dumps(metrics, indent=2), flush=True)
    print("saved", OUT, flush=True)


if __name__ == "__main__":
    main()
