# Post-training intervention, no weight updates, no oracle at input.
from go import *
import numpy as np
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
root=Path(sys.argv[1])/'artifacts'
def reduce(x,cap):
    # A positive cosine cap. Preserve norms and leave exact duplicates untouched if no orthogonal direction exists.
    if cap is None:return x
    a,b=x.unbind(1)
    u=F.normalize(a);v=F.normalize(b)
    rho=(u*v).sum(1,keepdim=True)
    residual=v-rho*u
    orth=F.normalize(residual)
    changed=(cap*u+math.sqrt(1-cap**2)*orth)*b.norm(dim=1,keepdim=True)
    return torch.stack([a,torch.where((rho>cap)&(residual.norm(dim=1,keepdim=True)>1e-4),changed,b)],1)
@torch.inference_mode()
def run(rows,seed):
    t,y=teacher(q,rows,3)
    m=Think().eval()
    m.load_state_dict(torch.load(root/f'query{seed}.pt',map_location='cpu',weights_only=True)['model'])
    x,c=q.prepare(rows)
    h,r,p,c=m.emit(q,x,c,None)
    z=(q.logits(h)/.2).softmax(-1)@q.e
    out=[]
    for cap in [None,.5,0.]:
        v=reduce(z,cap)
        assert torch.allclose(v.norm(dim=-1),z.norm(dim=-1),atol=.0001,rtol=1e-4)
        u,_,_,_=m.emit(q,v,c,Reader())
        logits=q.logits(u[:,0])
        out.append(torch.stack([cos(v[:,0],v[:,1]),kl(logits,q.logits(t[:,2])),logits.argmax(-1)==y[:,2],(v!=z).any(2).any(1)],1))
    return torch.stack(out).numpy()
rows=json.load(open('data.json'))['test']
rows=rows[:32]+rows[96:128]
data={}
for seed in [8601,8602]:
    v=np.concatenate([run(rows[j:j+8],seed) for j in range(0,len(rows),8)],axis=1)
    data[str(seed)]=v
    print(seed,'mean cosine, KL, accuracy, fraction changed, by cap none/.5/0',v.mean(1),flush=True)
np.savez('geometry.npz',**data)
