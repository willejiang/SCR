import json
import os
import shutil
import subprocess
import sys

import torch

print("python:", sys.version.replace("\n", " "))
print("torch:", torch.__version__, "cuda_available:", torch.cuda.is_available())
if torch.cuda.is_available():
    props = torch.cuda.get_device_properties(0)
    print("gpu:", props.name, "vram_gb:", round(props.total_memory / 1e9, 1))
    print(subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total,memory.used,utilization.gpu"], capture_output=True, text=True).stdout)

for pkg in ["transformers", "peft", "datasets", "accelerate", "trl", "bitsandbytes", "sentencepiece", "tokenizers"]:
    try:
        mod = __import__(pkg)
        print(pkg + ":", getattr(mod, "__version__", "ok"))
    except Exception as e:
        print(pkg + ": MISSING", type(e).__name__, str(e)[:120])

for path in [".", "/content", "/tmp"]:
    try:
        usage = shutil.disk_usage(path)
        print("disk", path, "free_gb:", round(usage.free / 1e9, 1))
    except Exception as e:
        print("disk", path, "ERR", e)

print("cwd:", os.getcwd())
