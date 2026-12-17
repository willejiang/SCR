import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, "results")


def load(name):
    with open(os.path.join(R, name), encoding="utf-8") as f:
        return json.load(f)


ae = load("autoencoder_finetuned.json")["metrics"]
gsm_scr = load("gsm_scr_local_298.json")
gsm_plain = load("gsm_plain_local_298.json")
inter = load("interrupt_all.json")

inter_rows = inter["predictions"]
by_kind = {}
for kind in ["insert", "none"]:
    rows = [p for p in inter_rows if p["kind"] == kind]
    by_kind[kind] = {
        "n": len(rows),
        "accuracy": sum(p["correct"] for p in rows) / len(rows),
        "valid_tags": sum(p["valid_tags"] for p in rows) / len(rows),
        "avg_tokens": sum(p["generated_tokens"] for p in rows) / len(rows),
    }

summary = {
    "autoencoder": ae,
    "gsm8k": {
        "scr": gsm_scr["metrics"],
        "plain": gsm_plain["metrics"],
        "scr_tokens_minus_plain": gsm_scr["metrics"]["avg_generated_tokens"] - gsm_plain["metrics"]["avg_generated_tokens"],
    },
    "interruption_synthetic": {
        **by_kind,
        "overall": inter["metrics"],
        "train_examples": 2000,
        "test_examples": 200,
        "epochs": 2,
    },
}
with open(os.path.join(R, "summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
