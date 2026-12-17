import json
import os
import random
import re
from typing import List

import spacy
from datasets import load_dataset

from scr_format import nlp_tag_sentence, strip_tags, normalize_text

random.seed(42)
OUT = "/content/scr_data"
os.makedirs(OUT, exist_ok=True)

nlp = spacy.load("en_core_web_sm")


def split_sentences(text: str) -> List[str]:
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    parts = re.split(r"(?<=[.!?])\s+", text)
    out = []
    for p in parts:
        p = p.strip()
        if 5 <= len(p.split()) <= 40 and re.search(r"[A-Za-z]", p) and "=" not in p:
            if not p.startswith("="):
                out.append(p)
    return out


def add_autoencoder_examples(sentences: List[str], path: str, split: str):
    rows = []
    for i, sent in enumerate(sentences):
        scr = nlp_tag_sentence(nlp, sent)
        if normalize_text(strip_tags(scr)) != normalize_text(sent):
            print("SKIP non-lossless", sent)
            continue
        rows.append({
            "id": f"{split}-{i}",
            "sentence": sent,
            "scr": scr,
            "prompt": (
                "Encode the sentence below as a Structured Concept Record (SCR). "
                "Keep every word in order. Use <CL> for clauses, <CORE> for the "
                "clause head, <SUBJ>/<OBJ>/<IOBJ> for arguments, and <MOD_TIME>/"
                "<MOD_LOC>/<MOD_MANNER>/<MOD_OTHER> for modifiers.\n"
                "Sentence: " + sent + "\nSCR:"
            ),
            "target": scr,
        })
        rows.append({
            "id": f"{split}-{i}-dec",
            "sentence": sent,
            "scr": scr,
            "prompt": (
                "Decode the Structured Concept Record (SCR) below into the original "
                "sentence. Remove all tags and keep the original words and order.\n"
                "SCR: " + scr + "\nSentence:"
            ),
            "target": sent,
        })
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(path, "examples", len(rows))
    return rows


def main():
    # ---------- natural-language sentences for the round-trip task ----------
    wt_train = load_dataset("Salesforce/wikitext", "wikitext-2-raw-v1", split="train")
    wt_val = load_dataset("Salesforce/wikitext", "wikitext-2-raw-v1", split="validation")
    train_sents = []
    for row in wt_train:
        train_sents.extend(split_sentences(row["text"]))
    val_sents = []
    for row in wt_val:
        val_sents.extend(split_sentences(row["text"]))
    random.shuffle(train_sents)
    random.shuffle(val_sents)
    train_sents = train_sents[:2000]
    val_sents = val_sents[:200]
    add_autoencoder_examples(train_sents, os.path.join(OUT, "autoencoder_train.jsonl"), "ae-train")
    add_autoencoder_examples(val_sents, os.path.join(OUT, "autoencoder_val.jsonl"), "ae-val")

    # ---------- GSM8K concept chains ----------
    gsm_train = load_dataset("openai/gsm8k", "main", split="train")
    gsm_test = load_dataset("openai/gsm8k", "main", split="test")

    def make_gsm(rows, path, split, limit):
        out = []
        for i, ex in enumerate(rows):
            if i >= limit:
                break
            q = ex["question"].strip()
            ans_full = ex["answer"].strip()
            if "####" not in ans_full:
                continue
            reasoning, final = ans_full.rsplit("####", 1)
            final = final.strip()
            reasoning = re.sub(r"<<[^>]*>>", "", reasoning)
            lines = [ln.strip() for ln in reasoning.split("\n") if ln.strip()]
            tagged_lines = []
            for ln in lines:
                # Treat each reasoning line as one or more sentences.
                for s in split_sentences(ln) or ([ln] if len(ln.split()) >= 3 else []):
                    tagged_lines.append(nlp_tag_sentence(nlp, s))
            if not tagged_lines:
                continue
            target = " ".join(tagged_lines) + "\n#### " + final
            prompt = (
                "Solve the math problem. Write the reasoning chain as SCR-tagged "
                "sentences, then give the final answer on a line of the form "
                "#### <answer>.\nQuestion: " + q + "\nSCR chain:"
            )
            out.append({
                "id": f"{split}-{i}",
                "question": q,
                "answer": final,
                "scr_chain": " ".join(tagged_lines),
                "prompt": prompt,
                "target": target,
            })
        with open(path, "w", encoding="utf-8") as f:
            for r in out:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(path, "examples", len(out))
        return out

    make_gsm(gsm_train, os.path.join(OUT, "gsm8k_train.jsonl"), "gsm-train", 3000)
    make_gsm(gsm_test, os.path.join(OUT, "gsm8k_test.jsonl"), "gsm-test", 300)

    # Print compact samples.
    for path in ["autoencoder_train.jsonl", "gsm8k_train.jsonl"]:
        print("\n---", path, "---")
        with open(os.path.join(OUT, path), encoding="utf-8") as f:
            for _ in range(2):
                row = json.loads(next(f))
                print(json.dumps({k: row[k] for k in ["id", "prompt", "target"]}, ensure_ascii=False)[:1400])


if __name__ == "__main__":
    main()
