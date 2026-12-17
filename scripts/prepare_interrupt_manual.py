import json
import os
import random
import re

OUT = "/content/scr_data"
# Local fallback path when run outside Colab.
if not os.path.isdir("/content"):
    OUT = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
os.makedirs(OUT, exist_ok=True)


def tag_sentence(s):
    s = s.strip()
    if s.startswith("Start with "):
        x = re.search(r"Start with (.+)\.", s).group(1)
        return f"<CL><CORE>Start</CORE> <MOD_OTHER>with {x}</MOD_OTHER>.</CL>"
    if s.startswith("Add "):
        x = re.search(r"Add (.+)\.", s).group(1)
        return f"<CL><CORE>Add</CORE> <OBJ>{x}</OBJ>.</CL>"
    if s.startswith("Multiply by "):
        x = re.search(r"Multiply by (.+)\.", s).group(1)
        return f"<CL><CORE>Multiply</CORE> <MOD_MANNER>by {x}</MOD_MANNER>.</CL>"
    if s.startswith("The running total is "):
        x = re.search(r"The running total is (.+)\.", s).group(1)
        return f"<CL><SUBJ>The running total</SUBJ> <CORE>is</CORE> <OBJ>{x}</OBJ>.</CL>"
    raise ValueError("unknown template: " + s)


def op_sentence(op, b):
    return {"add": f"Add {b}.", "mul": f"Multiply by {b}."}[op]


def apply_op(cur, op, b):
    if op == "add":
        return cur + b
    return cur * b


def make_ops(n):
    a = random.randint(1, 12)
    cur = a
    ops = []
    for _ in range(n):
        op = random.choice(["add", "mul"])
        b = random.randint(1, 9) if op == "add" else random.choice([2, 3])
        cur = apply_op(cur, op, b)
        ops.append((op, b))
    return a, ops


def prefix_parts(a, ops, k):
    parts = [f"Start with {a}.", f"The running total is {a}."]
    cur = a
    for op, b in ops[:k]:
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
    parts, cur = prefix_parts(a, ops, k)
    prefix_scr = " ".join(tag_sentence(s) for s in parts)
    if kind == "insert":
        iop = random.choice(["add", "mul"])
        ib = random.randint(1, 9) if iop == "add" else random.choice([2, 3])
        inserted = op_sentence(iop, ib)
        cont = [inserted]
        cur2 = apply_op(cur, iop, ib)
        cont.append(f"The running total is {cur2}.")
        for op, b in ops[k:]:
            cur2 = apply_op(cur2, op, b)
            cont.append(op_sentence(op, b))
            cont.append(f"The running total is {cur2}.")
        final = cur2
    else:
        inserted = "none."
        cont = []
        cur2 = cur
        for op, b in ops[k:]:
            cur2 = apply_op(cur2, op, b)
            cont.append(op_sentence(op, b))
            cont.append(f"The running total is {cur2}.")
        final = cur2
    target = " ".join(tag_sentence(s) for s in cont) + "\n#### " + str(final)
    prompt = (
        "Question: " + question + "\n"
        "Reasoning so far: " + prefix_scr + "\n"
        "New input: " + inserted + "\n"
        "Continue the SCR chain and give the final answer after ####."
    )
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


def main():
    for name, n, seed in [("interrupt_train", 2000, 21), ("interrupt_test", 200, 22)]:
        random.seed(seed)
        rows = [make_example("insert" if i % 2 == 0 else "none") for i in range(n)]
        path = os.path.join(OUT, name + ".jsonl")
        with open(path, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(path, len(rows))
        print(json.dumps(rows[0], ensure_ascii=False)[:1000])


if __name__ == "__main__":
    main()
