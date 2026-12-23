# Supplementary diagnostic. Teacher tokens are injected only here.
from go import *
import numpy as np
torch.set_num_threads(6)
@torch.no_grad()
def check(q,rows):
    t,y=teacher(q,rows,4)
    _,_,cache=q.start(rows)
    valid,pos,kv,count=cache
    out={}
    for k in (2,4):
        emb=q.e[y[:,:k]]
        ref=q.logits(t[:,k])
        def add(label,h):
            sc=q.logits(h)
            out[str(k)+label]=torch.stack((kl(sc,ref),sc.argmax(1)==ref.argmax(1)),1).cpu().numpy()
        # Compare causal vs bidirectional and last vs mean under known embeddings.
        for same in (True,False):
            positions=pos+(torch.full((k,),k-1) if same else torch.arange(k))
            for causal in (True,False):
                block=torch.ones(k,k,dtype=torch.bool)
                if causal:block=block.tril()
                mask=torch.cat([valid[:,None,:].expand(-1,k,-1),block[None].expand(len(rows),-1,-1)],2)
                states,_=q.call(emb,positions,mask,kv)
                lab=('_same' if same else '_separate')+('_causal' if causal else '_all')
                add(lab+'_mean',states.mean(1));add(lab+'_last',states[:,-1])
        selected=[0,1,k-1]
        zz=emb[:,selected]
        add('_threeHard',q.advance(zz,cache,k)[0])
        score=q.logits(t[:,selected])
        soft=(score/.25).softmax(-1)@q.e
        add('_threeSoft',q.advance(soft,cache,k)[0])
        add('_repeatFirst',q.advance(emb[:,:1].expand(-1,3,-1),cache,k)[0])
    return out
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
p=json.load(open('data.json'))['test']
p=p[:32]+p[128:160]
data=[check(q,p[j:j+8]) for j in range(0,len(p),8)]
arrays={k:np.concatenate([x[k] for x in data]) for k in data[0]}
np.savez('receiver.npz',**arrays)
for k,x in arrays.items():print(k,round(x[:,0].mean(),5),int(x[:,1].sum()))
