# Supplemental retrieval excluding the first state, not a generation score.
from go import *
torch.set_num_threads(5)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
root=Path(sys.argv[1])/'artifacts'
rows=json.load(open('data.json'))['test']
ref=torch.tensor(np.load(root/'A8901.npz')['ref'][:,:4])
@torch.inference_mode()
def collect():
    # Qwen final states for the GPU reference path in float32
    targets=[]
    for i in range(0,192,12):
        batch=rows[i:i+12]
        v,_,c=q.start(batch)
        t=[v]
        for j in range(3):
            v,c=q.step(q.e[ref[i:i+12,j,None]],c)
            t.append(v)
        targets.append(torch.stack(t,1))
    t=torch.cat(targets)
    ix=[];pool={}
    for i,y in enumerate(ref):
        a=pool.setdefault((i//96,int(y[0])),[])
        j=next((j for j in a if sorted(y.tolist())!=sorted(ref[j].tolist())),None)
        if j is None:a.append(i)
        else:ix.extend([j,i]);a.remove(j)
    for path in sorted(root.glob('[BCDE]*.pt')):
        m=Think(path.stem[0],Port())
        m.load_state_dict(torch.load(path,map_location='cpu',weights_only=True)['model'])
        zs=[]
        for i in range(0,192,24):
            x,k=q.prepare(rows[i:i+24])
            zs.append(m.emit(q,x,k)[2])
        z=torch.cat(zs)
        print(path.stem,'first, all, tail',end=' ')
        for sl in [slice(1),slice(4),slice(1,4)]:
            u,v=[F.normalize(a[:,sl].flatten(1),dim=1) for a in [z,t]]
            scores=u.reshape(16,12,-1)@v.reshape(16,12,-1).transpose(1,2)
            print(int((scores.argmax(-1)==torch.arange(12)).sum()),end=' ')
        d=(u[ix]*(v[ix]-v[ix].reshape(-1,2,v.size(1)).flip(1).reshape(-1,v.size(1)))).sum(1)
        print('matched tail',int((d>0).sum()),'of',len(ix),flush=True)
collect()
