"""Frozen CPU checks. Compare all valid two-digit pairs, not just evaluation inventory."""
import go as g,torch,json,sys,numpy as np
from pathlib import Path
from safetensors import safe_open
from tokenizers import Tokenizer
from torch.nn import functional as F
torch.set_num_threads(3)
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
root=Path(sys.argv[1])/'artifacts'
with safe_open('../reason_v5/qwen/model.safetensors',framework='pt',device='cpu') as fp:
    e=fp.get_tensor('model.embed_tokens.weight').half().float()
q=type('Toy',(),{'e':e})()
raw=json.load(open('data.json'));rows=raw['test']
g.prepare(q,raw['train'],rows)
assert list(g.vocab.values())==json.load(open(root/'words.json'))
strings=[f'({x},{y})' for x in range(10,90) for y in range(10,90)]
def target(strings):
    ids=[tok.encode(' '+s).ids for s in strings]
    assert all(len(s)<=12 for s in ids)
    t=F.normalize(e[:,:128],dim=1)
    t=F.pad(t,(0,0,1,0))
    ix=torch.tensor([[n+1 for n in a]+[0]*(12-len(a)) for a in ids])
    return F.normalize(t[ix].flatten(1),dim=1)
ext=target(strings)
pairs=[a for a in rows if a['tag']=='pair']
gold=np.array([a['w'][2] for a in pairs])
ji=torch.tensor([a['index'][2] for a in pairs])
assert torch.allclose(g.bank['targets'][ji],target(list(gold)),atol=1e-5)
digits=[(a['index'][j],a['w'][j]) for a in rows if a['tag']=='coord' for j in a['focus'][1:3]]
ids=torch.tensor([n for n,_ in digits]);dg=np.array([s for _,s in digits])
assert torch.allclose(g.bank['targets'][ids],target(list(dg)),atol=1e-5)
probes=torch.tensor([a['index'][2] for a in rows if a['tag']=='probe'])
trainix=sorted({a['index'][j] for a in raw['train'] for j,w in enumerate(a['w']) if w.isdigit() and len(w)==2})
labels=np.array(list(g.vocab.values()))[trainix]
print('arm uniqueCdigits/192 distinctCpacked/48 packed6400/96 both/48 15vs51 41vs14 grouped12vs34 collapsedFlash/23')
with torch.no_grad():
    for path in sorted(root.glob('*.pt')):
        m=g.model(path.stem[:2],'cpu')
        ck=torch.load(path,map_location='cpu',weights_only=True);assert ck['i']==800
        m.load_state_dict(ck['model']);m.eval()
        def enc(ix):return m.content(ix[None])[0]
        s=F.normalize(enc(ids),dim=1)@F.normalize(enc(torch.tensor(trainix)),dim=1).T
        unique=sum(set(labels[mask])=={t} for t,mask in zip(dg,(s>=s.amax(1,keepdim=True)-1e-6).numpy()))
        c=enc(ji);pr=np.array(strings)[(F.normalize(m.order(c),dim=1)@ext.T).argmax(1).numpy()]
        dist=lambda x:((x[::2]-x[1::2]).abs().amax(1)>1e-5)
        p=dist(enc(probes))
        print(path.stem,unique,int(dist(c).sum()),sum(pr==gold),(pr==gold).reshape(-1,2).all(1).sum(),*[bool(p[j]) for j in (0,1,3)],int((~p[6:]).sum()))
