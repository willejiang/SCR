import json,sys,collections
from pathlib import Path
import numpy as np
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
data=json.load(open('data.json'))
test=data['test'];tr=data['train']
root=Path(sys.argv[1])/'artifacts'
traintext={a['text'].strip().casefold() for a in tr}
assert all(a['text'].strip().casefold() not in traintext for a in test if a['kind']!='legacy')
for tag in ('pair','new'):
    vals=[a['text'].strip()[1:-1].split(',') for a in test if a['kind']==tag]
    assert all(a==b[::-1] for a,b in zip(vals[::2],vals[1::2]))
    assert all(len(a['ids'])==7 for a in test if a['kind']==tag)
print('name,tag,total,exact,wrong_len_only,wrong_len_and_pieces,same_len_bad,invalid_rows,correct_per_digit')
for seed in [9101,9102]:
    for arm in 'ABCDE':
        name=arm+str(seed);arr=np.load(root/(name+'.npz'))['pred']
        for tag in ('en','zh','pair','new'):
            count=collections.Counter();dig=[0]*4
            for a,p in zip(test,arr):
                if a['kind']!=tag:continue
                count['total']+=1
                pred=p[p!=-1].tolist()
                assert np.array_equal(p[:len(pred)],pred)
                if any(tok.id_to_token(i) is None for i in pred):count['invalid']+=1
                y=a['ids']
                if pred==y:count['exact']+=1
                elif len(y)==len(pred):count['same']+=1
                elif all(x==v for x,v in zip(pred,y)):count['pure']+=1
                else:count['mixed']+=1
                if tag in ('pair','new'):
                    for j,pos in enumerate([1,2,4,5]):dig[j]+=int(len(pred)>pos and pred[pos]==y[pos])
            print(name,tag,*[count[t] for t in ('total','exact','pure','mixed','same','invalid')],'/'.join(map(str,dig)) if tag in ('pair','new') else '-',sep=',')
