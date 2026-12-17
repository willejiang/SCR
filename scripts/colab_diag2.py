for pkg in ["spacy", "nltk", "sklearn", "sacrebleu", "evaluate", "matplotlib", "pandas", "huggingface_hub"]:
    try:
        mod = __import__(pkg)
        print(pkg + ":", getattr(mod, "__version__", "ok"))
    except Exception as e:
        print(pkg + ": MISSING", type(e).__name__, str(e)[:100])

try:
    from huggingface_hub import list_models
    print("hf hub reachable")
    for m in list_models(search="Qwen2.5-0.5B-Instruct", limit=3):
        print("model:", m.id)
except Exception as e:
    print("hf err:", type(e).__name__, str(e)[:200])
