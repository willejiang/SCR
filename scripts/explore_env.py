import time
import os
import spacy

print("loading spaCy model...")
try:
    nlp = spacy.load("en_core_web_sm")
except Exception as e:
    print("spacy load failed:", e)
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")
print("spacy ok", nlp.meta.get("version"))

examples = [
    "The cat sat on the mat because it was tired.",
    "Natalia sold clips to 48 of her friends in April, and then she sold half as many clips in May.",
    "What is the total number of clips she sold in April and May?",
]
for s in examples:
    doc = nlp(s)
    print("\nSENT:", s)
    print([(t.text, t.dep_, t.head.text, t.pos_) for t in doc])

print("\nloading tokenizer/model...")
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

name = "Qwen/Qwen2.5-0.5B-Instruct"
t0 = time.time()
tok = AutoTokenizer.from_pretrained(name, use_fast=True)
print("tokenizer loaded", tok.__class__.__name__, "vocab", len(tok), "time", round(time.time()-t0, 1))
tags = ["<CL>", "</CL>", "<CORE>", "</CORE>", "<SUBJ>", "</SUBJ>", "<OBJ>", "</OBJ>",
        "<IOBJ>", "</IOBJ>", "<MOD_TIME>", "</MOD_TIME>", "<MOD_LOC>", "</MOD_LOC>",
        "<MOD_MANNER>", "</MOD_MANNER>", "<MOD_OTHER>", "</MOD_OTHER>"]
added = tok.add_special_tokens({"additional_special_tokens": tags})
print("added special token ids", added, "vocab now", len(tok))
print("tag encoding:", tok.encode("<SUBJ> The cat </SUBJ>", add_special_tokens=False)[:20])

t0 = time.time()
model = AutoModelForCausalLM.from_pretrained(name, dtype=torch.bfloat16, device_map="auto")
print("model loaded", round(time.time()-t0, 1), "s", model.config.torch_dtype)
model.resize_token_embeddings(len(tok))
print("model device", next(model.parameters()).device)

print("\nloading datasets...")
from datasets import load_dataset
for spec in [("wikitext", "wikitext-2-raw-v1"), ("gsm8k", "main")]:
    try:
        ds = load_dataset(spec[0], spec[1], split="train", streaming=False)
        print(spec, "ok", len(ds), ds[0])
    except Exception as e:
        print(spec, "FAILED", type(e).__name__, str(e)[:300])
