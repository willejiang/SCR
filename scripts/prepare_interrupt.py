import json
import os
import random

import spacy

from scr_format import nlp_tag_sentence, normalize_text, strip_tags

random.seed(7)
OUT = "/content/scr_data"
os.makedirs(OUT, exist_ok=True)
nlp = spacy.load("en_core_web_sm")


def op_sentence(op, b):
    return {"add": f"Add {b}.", "sub": f"Subtract {b}.", "mul": f"Multiply by {b}."}[op]


def apply_op(cur, op, b):
    if op == "add":
        return cur + b
    if op == "sub":
        return cur - b
    return cur * b


def make_ops(n):
    a = random.randint(1, 12)
    cur = a
    ops = []
    for _ in range(n):
        op = random.choice(["add", "mul"])
        if op == "add":
            b = random.randint(1, 9)
        elif op == "sub":
            b = random.randint(1, min(9, max(1, cur - 1)))
            if cur - b < 0:
                op, b = "add", random.randint(1, 9)
        else:
            b = random.choice([2, 3])
        cur = apply_op(cur, op, b)
        ops.append((op, b))
    return a, ops


def chain(a, ops, start=0, initial=None):
    cur = a if initial is None else initial
    parts = []
    if start == 0:
        parts.append(f"Start with {a}.")
        parts.append(f"The running total is {cur}.")
    for op, b in ops[start:]:
        cur = apply_op(cur, op, b)
        parts.append(op_sentence(op, b))
        parts.append(f"The running total is {cur}.")
    return parts, cur


def make_example(kind):
    n = random.randint(3, 5)
    a, ops = make_ops(n)
    k = random.randint(1, n - 1)
    question = "Start with " + str(a) + ". " + " ".join(op_sentence(op, b) for op, b in ops)
    question += " What is the final number?"

    prefix_parts, _ = chain(a, ops, start=0, initial=a)
    # prefix_parts currently includes all operations; keep only through k.
    prefix_parts = prefix_parts[: 2 + 2 * k]
    prefix_scr = " ".join(nlp_tag_sentence(nlp, s) for s in prefix_parts)

    # Value after the first k original operations.
    cur = a
    for op, b in ops[:k]:
        cur = apply_op(cur, op, b)

    if kind == "insert":
        iop = random.choice(["add", "mul"])
        if iop == "sub":
            ib = random.randint(1, min(9, max(1, cur - 1)))
            if cur - ib < 0:
                iop, ib = "add", random.randint(1, 9)
        elif iop == "add":
            ib = random.randint(1, 9)
        else:
            ib = random.choice([2, 3])
        insert_text = op_sentence(iop, ib)
        continuation_parts = [insert_text]
        cur2 = apply_op(cur, iop, ib)
        continuation_parts.append(f"The running total is {cur2}.")
        for op, b in ops[k:]:
            cur2 = apply_op(cur2, op, b)
            continuation_parts.append(op_sentence(op, b))
            continuation_parts.append(f"The running total is {cur2}.")
        final = cur2
        inserted = insert_text
    else:
        inserted = "none."
        continuation_parts = []
        cur2 = cur
        for op, b in ops[k:]:
            cur2 = apply_op(cur2, op, b)
            continuation_parts.append(op_sentence(op, b))
            continuation_parts.append(f"The running total is {cur2}.")
        final = cur2

    continuation_scr = " ".join(nlp_tag_sentence(nlp, s) for s in continuation_parts)
    prompt = (
        "Question: " + question + "\n"
        "Reasoning so far: " + prefix_scr + "\n"
        "New input: " + inserted + "\n"
        "Continue the SCR chain and give the final answer after ####."
    )
    target = continuation_scr + "\n#### " + str(final)
    return {
        "id": f"{kind}-{random.randint(0, 10**9)}",
        "kind": kind,
        "question": question,
        "prefix_scr": prefix_scr,
        "insert": inserted,
        "answer": str(final),
        "prompt": prompt,
        "target": target,
    }


def make_split(n, seed):
    random.seed(seed)
    rows = [make_example("insert" if i % 2 == 0 else "none") for i in range(n)]
    return rows


def main():
    for name, n, seed in [("interrupt_train", 2000, 11), ("interrupt_test", 200, 12)]:
        rows = make_split(n, seed)
        path = os.path.join(OUT, name + ".jsonl")
        with open(path, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(path, len(rows))
        print(json.dumps(rows[0], ensure_ascii=False)[:1200])


if __name__ == "__main__":
    main()
