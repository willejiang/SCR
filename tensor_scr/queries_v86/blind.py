import json,random,sys
import numpy as np
from pathlib import Path
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
d=json.load(open('data.json'))['test']
p=Path(sys.argv[1])/'artifacts'
files=['late8601','query8601','margin8601','query8601D','query8601E']
a={f:np.load(p/(f+'.npz'))['ids'].reshape(192,8) for f in files}
a['native']=np.load(p/(files[0]+'.npz'))['ref'].reshape(192,8)
rng=random.Random(8686)
blind=[];key={}
for i in list(range(8))+list(range(96,104)):
    names=list(a);rng.shuffle(names)
    key[i]=dict(zip('ABCDEF',names))
    blind.append(dict(id=i,prefix=d[i]['prefix'],answers={k:tok.decode(a[n][i].tolist(),skip_special_tokens=False) for k,n in key[i].items()}))
json.dump(key,open('key.json','w'))
for j in range(4):
    json.dump(blind[4*j:4*j+4],open('blind%d.json'%j,'w'),ensure_ascii=False)
