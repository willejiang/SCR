from score import *
from run import torch,Grain,Qwen,Reader,load_d,tokens,content,hashlib,F,math
torch.set_num_threads(3)
def ids(a,u):return [a['ids'][p] for p in a['spans'][u]]
f=Path('../reason_v5/qwen/model.safetensors')
assert hashlib.sha256(f.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
q=Qwen(f,'cpu');q.e=q.e.half().float()
codec=load_d(9101,'cpu')
reader=Reader('C');reader.load_state_dict(torch.load('C9101.pt',map_location='cpu',weights_only=True)['reader'])
reader.eval().requires_grad_(False)
def get(k):
    net=Grain('D1')
    ck=torch.load(root/(k+'.pt'),map_location='cpu',weights_only=True)
    assert ck['i']==1200
    missing,extra=net.load_state_dict(ck['model'],strict=False);assert not missing and all(t.startswith('lora.') for t in extra)
    net.eval().requires_grad_(False)
    v=torch.arange(30)[None]<torch.tensor([len(a['w']) for a in rows])[:,None]
    y=torch.full((len(rows),30,12),-1)
    y[v]=tokens([dict(ids=ids(a,u)) for a in rows for u in range(len(a['w']))],'cpu')
    c=torch.zeros(len(rows),30,128)
    c[v]=torch.cat([content(codec,q,g) for g in y[v].split(512)])
    g=torch.tensor(z[k]['merge'])
    x=net.decode(*net.encode(torch.zeros(len(rows),30,896),c,v,g)[0])[2]
    ix=I[:,None],np.stack([i,h],1)
    return x[ix].reshape(-1,128),y[ix].reshape(-1,12),torch.tensor(z[k]['lex'][ix]).reshape(-1,12)
def vocab():
    return codec.reduce(F.normalize(q.e,dim=1)*math.sqrt(896))
def top(x,tab):
    return torch.cat([(b@F.normalize(tab,dim=1).T).argmax(1) for b in F.normalize(x,dim=1).split(256)])
def single(tab):
    return codec.c[1](codec.combine(F.pad(tab[:,None,:],(0,64,0,3))).flatten(1))
def check(k,x,y,old,new):
    length=(y>=0).sum(1)
    a,b=(old==y).all(1),(new==y).all(1)
    for g in (length==1,length>1,length>0):
        print(k,int(g.sum()),'before after gains regressions',int(a[g].sum()),int(b[g].sum()),int((~a&b&g).sum()),int((a&~b&g).sum()))
    for t in (a,b):print('joint',int((t.view(-1,2).all(1).numpy()&m[k]['both']).sum()),len(rows))
    for t in torch.where(~a&b)[0][:3]:
        print('repair',int(t)//2,*[tok.decode(g[t][g[t]>=0].tolist()) for g in (old,new)])
if __name__=='__main__':
    tab=single(vocab())
    for k in 'CDE':
        x,y,old=get(k);new=old.clone();sel=reader.length(x).argmax(1)==0
        new[sel]=-1;new[sel,0]=top(x[sel],tab)
        check(k,x,y,old,new)
