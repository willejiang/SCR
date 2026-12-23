# Where does the second forecast fail? Frozen diagnostic only.
from go import *
import numpy as np
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
root=Path(sys.argv[1])/'artifacts'
@torch.inference_mode()
def work(rows,m):
    x,c=q.prepare(rows);t,y=teacher(q,rows,2)
    goal=q.logits(t[:,1])
    oracle=q.e[y[:,0]]
    results={}
    for key,v in [('trained',m.queries[1].expand(len(x),-1)),('zero',oracle*0),('teacher',oracle),('donor',oracle.roll(1,0))]:
        probes=torch.stack([x[:,-1]+m.queries[0],v],1)
        h,_=q.block(x,c,queries=probes)
        h0,a,b=h.unbind(1)
        raw=torch.stack([h0+.15*(a-h0),b],1)+m.delta(torch.cat([h0,a,b],1)).view(len(x),2,D)
        r=m.r(F.layer_norm(raw,(D,))).tanh()
        p=m.ptr(r).softmax(-1)
        u=raw+.12*m.gate(r).sigmoid()*(p@raw-raw)
        for stage,z in [('probe',b),('read',u[:,1])]:
            s=q.logits(z)
            results[key+stage]=torch.stack([kl(s,goal),(s.argmax(1)==y[:,1]).float()],1).numpy()
    return results
rows=json.load(open('data.json'))['test']
rows=rows[:32]+rows[96:128]
for seed in (8601,8602):
    model=Think().eval()
    model.load_state_dict(torch.load(root/f'query{seed}.pt',map_location='cpu',weights_only=True)['model'])
    out=[work(rows[j:j+8],model) for j in range(0,len(rows),8)]
    for k in out[0]:
        a=np.concatenate([v[k] for v in out])
        print(seed,k,round(a[:,0].mean(),4),int(a[:,1].sum()),flush=True)
