from go import *
torch.set_num_threads(2);torch.manual_seed(9400)
raw=json.load(open('data.json'));rows=raw['train'][:8]
for a in raw['train']+raw['test']:
    assert len(a['w'])<=M and all(1<=len(s)<=12 for s in a['spans'])
    if 'R' in a['edits']:
        i,j=a['R'];assert {a['r'][i],a['r'][j]}=={2,3} and a['h'][i]==a['h'][j]
    if 'P' in a['edits']:
        i,j=a['P'];assert a['r'][i]==a['r'][j]==4 and a['h'][i]!=a['h'][j]
assert not {tuple(a['ids']) for a in raw['train']}&{tuple(a['ids']) for a in raw['test']}
f=Path('../reason_v5/qwen/model.safetensors')
if f.exists():
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
    q=Qwen(f,'cpu')
    base=prepare(q,rows)
    flat=[dict(ids=[a['ids'][j] for j in sp]) for a in rows for sp in a['spans']]
    c=torch.zeros(8,M,128);c[base[1]]=content(load_d(9101,'cpu'),q,tokens(flat,'cpu'))
    data=(base[0],c,*base[1:])
else:
    def tag(k):return torch.tensor([a[k]+[0]*(M-len(a[k])) for a in rows])
    data=(torch.randn(8,M,D),torch.randn(8,M,128),torch.arange(M)[None]<torch.tensor([len(a['w']) for a in rows])[:,None],tag('r'),tag('h'),tag('R')[:,:2],tag('P')[:,:2])
reader=Reader('C')
for seed in [9101,9102]:
    load_d(seed,'cpu')
    reader.load_state_dict(torch.load(f'C{seed}.pt',map_location='cpu',weights_only=True)['reader'])
for name in [i+j for i in 'ABCD' for j in '01']:
    m=Grain(name)
    loss,_,_=m.step(*data);loss.backward()
    assert m.route[0].weight.grad.norm()>0
    assert all(torch.isfinite(p.grad).all() for p in m.parameters() if p.grad is not None)
    m.eval()
    mask=torch.zeros_like(data[2]);mask[:,1]=True
    u=m.encode(*data[:3],mask)[0];z,r,p,g,v=u
    assert not z[:,2].any() and not z[:,0,128:].any()
    if m.member:assert not z[:,:,256:].any() and r[:,2].abs().sum()>0
    else:assert not r[:,2].any() and not p[:,2].any()
    a,h,x=m.decode(*u)
    for op in 'RP':
        pair=torch.tensor([[2,4]]*8);edited=m.edit(u,op,pair)
        for old,new in zip(u,m.edit(edited,op,pair)):assert torch.equal(old,new)
        aa,hh,xx=m.decode(*edited);assert torch.equal(x,xx)
        if m.separate and op=='R':assert torch.equal(h,hh)
        if m.member and op=='R':assert torch.equal(a[:,[4,2]],aa[:,[2,4]])
        if m.member and op=='P':assert torch.allclose(h[:,[4,2]],hh[:,[2,4]],atol=1e-5)
    d=evaluate(m,data,rows,reader,torch.randn(50,128).half())
    assert d['out'].shape==(8,M,2)
    print(name,sum(p.numel() for p in m.parameters()))
print('PASS')
