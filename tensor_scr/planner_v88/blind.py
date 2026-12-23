import json,random,sys
import numpy as np
from pathlib import Path
from tokenizers import Tokenizer
p=Path(sys.argv[1])/'artifacts'
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
rows=json.load(open('data.json'))['test']
def dec(x):return tok.decode(x.flatten().tolist(),skip_special_tokens=False)
rng=random.Random(87123)
items=[];keys={}
for idx in [*range(8),*range(96,104)]:
    keys[idx]=dict(zip('abcde',rng.sample(list('ABCDE'),5)))
    ref=np.load(p/'A8801.npz')['ref'][idx]
    items.append(dict(id=idx,prefix=rows[idx]['prefix'],reference=dec(ref),answers={k:dec(np.load(p/(v+'8801.npz'))['ids'][idx]) for k,v in keys[idx].items()}))
json.dump(keys,open('key.json','w'))
for j in range(4):json.dump(items[j*4:j*4+4],open(f'blind{j}.json','w'),ensure_ascii=False)
