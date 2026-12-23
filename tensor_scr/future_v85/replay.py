# Independent CPU first-block diagnostic. No model selection.
from go import *
import numpy as np
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
ex=json.load(open('data.json'))['test']
ex=ex[:32]+ex[128:160]
@torch.no_grad()
def check(rows):
    h,_,cache=q.start(rows)
    t,y=teacher(q,rows,4)
    valid,pos,kv,_=cache
    results={}
    for k in [2,4]:
        target=q.logits(t[:,k])
        ix=[0,1,k-1]
        versions={'true':q.e[y[:,ix]]}
        for seed in [8501,8502]:
            m=Future().eval()
            m.load_state_dict(torch.load(f'scr8501/artifacts/final{seed}k{k}.pt',map_location='cpu',weights_only=True))
            versions[str(seed)]=m.feedback(q,m.emit(h,k))
        for name,z in versions.items():
            for layout in ['same','spread']:
                positions=pos+(torch.full((3,),k-1) if layout=='same' else torch.tensor(ix))
                mask=torch.zeros(len(rows),1,valid.size(1)+3)
                mask[:,:,:-3].masked_fill_(~valid[:,None],-torch.inf)
                mask[:,:,-3:]=math.log(k/3)
                states,_=q.call(z,positions,mask,kv)
                for read,u in [('mean',states.mean(1)),('last',states[:,-1])]:
                    scores=q.logits(u)
                    results[f'{k}_{name}_{layout}_{read}']=torch.stack([kl(scores,target),scores.argmax(1)==target.argmax(1)],1).numpy()
    return results
parts=[check(ex[j:j+8]) for j in range(0,len(ex),8)]
d={k:np.concatenate([p[k] for p in parts]) for k in parts[0]}
np.savez('replay.npz',**d)
for k,a in d.items():print(k,round(a[:,0].mean(),4),int(a[:,1].sum()))
