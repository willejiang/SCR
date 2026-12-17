import json
import os

from scr_format import normalize_text, strip_tags

OUT = "/content/scr_data"
for split in ["train", "test"]:
    src = os.path.join(OUT, f"gsm8k_{split}.jsonl")
    dst = os.path.join(OUT, f"gsm8k_plain_{split}.jsonl")
    n = 0
    with open(src, encoding="utf-8") as fi, open(dst, "w", encoding="utf-8") as fo:
        for line in fi:
            r = json.loads(line)
            plain = normalize_text(strip_tags(r["scr_chain"]))
            out = {
                "id": r["id"],
                "question": r["question"],
                "answer": r["answer"],
                "prompt": (
                    "Solve the math problem. Write the reasoning chain in natural "
                    "language, then give the final answer on a line of the form "
                    "#### <answer>.\nQuestion: " + r["question"] + "\nReasoning:"
                ),
                "target": plain + "\n#### " + r["answer"],
            }
            fo.write(json.dumps(out, ensure_ascii=False) + "\n")
            n += 1
    print(dst, n)
