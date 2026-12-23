from net import *
from safetensors import safe_open
import numpy as np
with safe_open('../reason_v5/qwen/model.safetensors',framework='pt',device='cpu') as fp:
    emb=fp.get_tensor('model.embed_tokens.weight').half().float()
data=json.load(open('data.json'))
def key(x,j):return tuple(x['ids'][t] for t in x['spans'][j])
vocab={}
for a in data['train']:
    for j,s in enumerate(a['w']):vocab.setdefault(key(a,j),s)
nums=[(key(a,j),a['w'][j],i,j) for i,a in enumerate(data['test']) if a['tag']=='coord' for j in a['focus'][1:3]]
print('train words',len(vocab),'digits seen',sum(t in vocab for t,*_ in nums))
def vec(lst):return F.normalize(torch.stack([emb[list(t)].mean(0) for t in lst]),dim=1)*math.sqrt(D)
t=vec(vocab);q=vec([n[0] for n in nums])
for s in ['15','51','41','14']:
    print(s,[k for k,v in vocab.items() if v==s])
words=np.asarray(list(vocab.values()))
gold=np.array([s for _,s,*_ in nums])
raw=np.asarray(json.load(open('scr9001/artifacts/words.json')))
for seed in [9001,9002]:
    name='F'+str(seed);m=Codec('F')
    m.load_state_dict(torch.load('scr9001/artifacts/'+name+'.pt',map_location='cpu',weights_only=True)['model'])
    d=np.load('scr9001/artifacts/'+name+'.npz')
    print(name,'original exact',sum(raw[d['lex'][i,j]]==s for _,s,i,j in nums),'of',len(nums))
    with torch.no_grad():
        for label,a,b in [('C',m.c(q),m.c(t)),('lex',m.lex(m.c(q)),t)]:
            scores=F.normalize(a,dim=1)@F.normalize(b,dim=1).T
            near=words[scores.argmax(1).numpy()]
            match=(scores>=scores.amax(1,keepdim=True)-1e-6).numpy()
            unique=np.array([set(words[v])=={s} for v,s in zip(match,gold)])
            print(label,'top1',sum(near==gold),'unique correct',sum(unique),'contains correct',sum(s in words[v] for v,s in zip(match,gold)))
            for s in ['15','41']:
                j=list(gold).index(s)
                print(s,words[match[j]][:8])
