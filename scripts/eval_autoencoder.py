import json
import os
import re
import importlib
import sys

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
from nltk.translate.bleu_score import sentence_bleu

if "scr_format" in sys.modules:
    importlib.reload(sys.modules["scr_format"])
from scr_format import SPECIAL_TOKENS, normalize_text, strip_tags, validate_tags

MODE = os.environ.get("MODE", "finetuned")
LIMIT = int(os.environ.get("LIMIT", "0")) or None
MAX_NEW = int(os.environ.get("MAX_NEW", "256"))
BATCH = int(os.environ.get("BATCH", "8"))
MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"
ADAPTER = "/content/scr_models/ae_lora"
VAL = "/content/scr_data/autoencoder_val.jsonl"
OUT = f"/content/scr_results/autoencoder_{MODE}.json"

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


def main():
    rows = [json.loads(x) for x in open(VAL, encoding="utf-8")]
    if LIMIT:
        rows = rows[:LIMIT]
    print("mode", MODE, "rows", len(rows), flush=True)

    if MODE == "finetuned":
        tok = AutoTokenizer.from_pretrained(ADAPTER, use_fast=True)
        base = AutoModelForCausalLM.from_pretrained(MODEL_NAME, dtype=torch.bfloat16, device_map="auto")
        base.resize_token_embeddings(len(tok))
        model = PeftModel.from_pretrained(base, ADAPTER)
        model.eval()
        model.config.use_cache = True
    else:
        tok = AutoTokenizer.from_pretrained(MODEL_NAME, use_fast=True)
        model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, dtype=torch.bfloat16, device_map="auto")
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
        enc = tok(prompts, return_tensors="pt", padding=True, truncation=True, max_length=640).to("cuda")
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
            if r["id"].endswith("-dec"):
                hyp = gen
                pred_sentence = hyp
            else:
                hyp = gen
                pred_sentence = strip_tags(hyp)
            out_row = {
                "id": r["id"],
                "kind": "decode" if r["id"].endswith("-dec") else "encode",
                "sentence": r["sentence"],
                "target": r["target"],
                "prediction": hyp,
            }
            preds.append(out_row)
        print("done", min(start + BATCH, len(rows)), flush=True)

    enc_rows = [p for p in preds if p["kind"] == "encode"]
    dec_rows = [p for p in preds if p["kind"] == "decode"]

    def exact(a, b):
        return normalize_text(a) == normalize_text(b)

    def bleu(ref, hyp):
        return sentence_bleu([normalize_text(ref).split()], normalize_text(hyp).split(), weights=(0.5, 0.5))

    metrics = {
        "mode": MODE,
        "n_encode": len(enc_rows),
        "n_decode": len(dec_rows),
        "encode_exact_tagged": sum(exact(p["prediction"], p["target"]) for p in enc_rows) / max(1, len(enc_rows)),
        "encode_exact_yield": sum(exact(strip_tags(p["prediction"]), p["sentence"]) for p in enc_rows) / max(1, len(enc_rows)),
        "encode_valid_tags": sum(validate_tags(p["prediction"]) for p in enc_rows) / max(1, len(enc_rows)),
        "decode_exact": sum(exact(p["prediction"], p["target"]) for p in dec_rows) / max(1, len(dec_rows)),
        "decode_bleu": sum(bleu(p["target"], p["prediction"]) for p in dec_rows) / max(1, len(dec_rows)),
        "decode_no_tags": sum(not re.search(r"</?[A-Z_]+>", p["prediction"]) for p in dec_rows) / max(1, len(dec_rows)),
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"metrics": metrics, "predictions": preds}, f, ensure_ascii=False, indent=2)
    print(json.dumps(metrics, indent=2), flush=True)
    print("saved", OUT, flush=True)


if __name__ == "__main__":
    main()
