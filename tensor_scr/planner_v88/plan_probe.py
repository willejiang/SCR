# Frozen plan diagnostics before the second half of the network.
from go import *
torch.set_num_threads(6)
root=Path(sys.argv[1])/'artifacts'
rows=json.load(open('data.json'))['test']
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
ref=torch.tensor(np.load(root/'A8801.npz')['ref'][:,:4])
e=F.normalize(q.e[ref],dim=-1)
@torch.no_grad()
def states(batch):
    x,c=q.prepare(batch)
    v=[]
    def hook(i,h,norm):
        if i==12:v.append(h[:,-1].float())
        return h
    q.block(x,c,bridge=hook)
    return v[0]
with torch.inference_mode():
    v=torch.cat([states(rows[i:i+16]) for i in range(0,len(rows),16)])
    pool={};pairs=[]
    for i,y in enumerate(ref):
        a=pool.setdefault((i//96,int(y[0])),[])
        j=next((j for j in a if sorted(y.tolist())!=sorted(ref[j].tolist())),None)
        if j is None:a.append(i)
        else:pairs.append([j,i]);a.remove(j)
    ix=torch.tensor(pairs)
    print('disjoint pairs with same first token',len(ix))
    for n in ['C8801','C8802','E8801','E8802']:
        m=Think(n[0],Port())
        m.load_state_dict(torch.load(root/(n+'.pt'),map_location='cpu',weights_only=True)['model'])
        z=F.normalize(m.plan(v),dim=-1)
        print(n,'12-way full, first, tail')
        for emb in [e.mean(1),e[:,0],e[:,1:].mean(1)]:
            k=F.normalize(emb,dim=-1)
            scores=z.view(16,12,-1)@k.view(16,12,-1).transpose(1,2)
            print(int((scores.argmax(-1)==torch.arange(12)).sum()),end=' ')
        delta=(z[ix]*(k[ix]-k[ix.flip(1)])).sum(-1)
        print('tail correct',int((delta>0).sum()),'both',int((delta>0).all(1).sum()),'ties',int((delta==0).sum()))
