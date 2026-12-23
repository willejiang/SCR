import json,random
import numpy as np
from tokenizers import Tokenizer
from pathlib import Path
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
d=json.load(open('data.json'))['test']
p=Path('scr8501/artifacts')
files=['normal8501k2','normal8501k4','normal8502k2','normal8502k4']
a={f:np.load(p/(f+'.npz'))['ids'].reshape(256,12) for f in files}
a['native']=np.load(p/(files[0]+'.npz'))['ref'].reshape(256,12)
rng=random.Random(8584)
blind=[];key={}
for i in list(range(8))+list(range(128,136)):
    names=list(a);rng.shuffle(names)
    key[i]=names
    blind.append([i,d[i]['prefix'],*[tok.decode(a[n][i].tolist(),skip_special_tokens=False) for n in names]])
json.dump(key,open('key.json','w'))
for j in range(4):
    json.dump(blind[4*j:4*j+4],open('blind%d.json'%j,'w'),ensure_ascii=False)
