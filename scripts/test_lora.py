import time
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig, get_peft_model
from scr_format import SPECIAL_TOKENS

name = "Qwen/Qwen2.5-0.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name, use_fast=True)
print("add tags:", tok.add_special_tokens({"additional_special_tokens": SPECIAL_TOKENS}))
model = AutoModelForCausalLM.from_pretrained(name, dtype=torch.bfloat16, device_map="auto")
model.resize_token_embeddings(len(tok))
model.config.use_cache = False

cfg = LoraConfig(
    r=16, lora_alpha=32, lora_dropout=0.05,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    modules_to_save=["embed_tokens", "lm_head"],
    task_type="CAUSAL_LM",
)
model = get_peft_model(model, cfg)
model.print_trainable_parameters()

ids = tok("Encode this: <CL><SUBJ>The cat</SUBJ> <CORE>sat</CORE>.</CL>", return_tensors="pt").to("cuda")
out = model(**ids, labels=ids["input_ids"])
loss = out.loss
print("loss", float(loss))
loss.backward()
print("backward ok; allocated_gb:", round(torch.cuda.memory_allocated()/1e9, 2))
