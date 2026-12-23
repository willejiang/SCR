from go import *
torch.set_num_threads(2)
torch.manual_seed(9255)
r=json.load(open('data.json'));tr=r['train'];te=r['test']
assert all(1<=len(a['ids'])<=12 for a in tr+te)
assert not {tuple(a['ids']) for a in tr}&{tuple(a['ids']) for a in te if a['kind']!='legacy'}
f=Path('../reason_v5/qwen/model.safetensors')
if f.exists():
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
    q=Qwen(f,'cpu')
else:q=type('Q',(),{'e':torch.randn(152000,896)})()
banks=vocab(q)
y=tokens(te[:8],'cpu')
for seed in (9101,9102):
    b=load_d(seed,'cpu');c=content(b,q,y)
    assert c.shape==(8,128) and not c.requires_grad and not torch.allclose(c[0],c[1])
    if f.exists():
        items,res=graph(b,q,r['graph'][::65])
        assert len(items)>0 and res['out'].shape==(4,32,2)
for k in 'ABCDE':
    m=Reader(k)
    t=banks[int(k=='E')]
    loss(m,c,y,t,banks[0],torch.arange(500)).backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in m.parameters())
    if k=='D':
        u=shift(y,banks[0]);a=m(c,u)
        u[:,5:]=torch.randn_like(u[:,5:])
        assert torch.allclose(a[:,:5],m(c,u)[:,:5],atol=1e-5)
    assert infer(m,c,t[:512].half(),banks[0]).shape==y.shape
    print(k,sum(p.numel() for p in m.parameters()))
s=Path('go.py').read_text()
exec('tr=r["train"];'+s.split("tr=raw['train'];")[1].split('    for seed in seeds:')[0].replace('\n    assert','\nassert'))
print('smoke',[(a['text'],len(a['ids'])) for a in smoke])
