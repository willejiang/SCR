from datasets import load_dataset

specs = [
    ("Salesforce/wikitext", "wikitext-2-raw-v1", "train"),
    ("openai/gsm8k", "main", "train"),
    ("wikitext", "wikitext-2-raw-v1", "train"),
    ("gsm8k", "main", "train"),
]
for name, config, split in specs:
    try:
        ds = load_dataset(name, config, split=split)
        print(name, config, "OK", len(ds))
        print(ds[0])
    except Exception as e:
        print(name, config, "FAIL", type(e).__name__, str(e)[:240])
