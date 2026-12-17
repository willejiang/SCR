import gc
import torch

for name in ["model", "peft_model", "student", "teacher"]:
    if name in globals():
        try:
            del globals()[name]
        except Exception:
            pass
gc.collect()
torch.cuda.empty_cache()
print("allocated_gb:", round(torch.cuda.memory_allocated() / 1e9, 2))
print("cached_gb:", round(torch.cuda.memory_reserved() / 1e9, 2))
