# Supplemental, fixed before inspecting held-out results.
from go import *
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
root=Path(sys.argv[1])/'artifacts'
data=json.load(open('data.json'))['test']
ref=torch.tensor(np.load(root/'A8901.npz')['ref'][:,:4])
pool={};ix=[]
for i,y in enumerate(ref):
    a=pool.setdefault((i//96,int(y[0])),[])
    j=next((j for j in a if sorted(y.tolist())!=sorted(ref[j].tolist())),None)
    if j is None:a.append(i)
    else:ix.extend([j,i]);a.remove(j)
assert ix and torch.equal(ref[ix][::2,0],ref[ix][1::2,0])
y=ref[ix]
other=y.reshape(-1,2,4).flip(1).reshape(-1,4)
rotate=torch.cat([y[:,:1],y[:,1:].roll(1,1)],1)
repeat=y[:,:1].expand_as(y)
print('same first',len(ix),'of',len(data))
@torch.inference_mode()
def run():
    x,c=q.prepare([data[i] for i in ix])
    for path in sorted(root.glob('[ABCDE]*.pt')):
        m=Think(path.stem[0],Port())
        m.load_state_dict(torch.load(path,map_location='cpu',weights_only=True)['model'])
        def score(logits,a):
            return logits.gather(-1,a[:,:,None]).squeeze(-1)[:,1:].mean(1)
        def report(edit):
            u=m.emit(q,x,c,edit)[0]
            s=q.logits(u)
            print(path.stem,edit,end=' ')
            for v in [other,rotate,repeat]:
                mask=(v!=y).any(1)
                delta=score(s,y)-score(s,v)
                print('%d/%d both=%d'%(int((delta[mask]>0).sum()),int(mask.sum()),int((delta>0).reshape(-1,2).all(1).sum())),end=' ')
            print(flush=True)
        report('normal')
        if m.arm in 'BC':
            report('fact') # adjacent pairs, swap within each natural pair
            report('offplan')
run()
