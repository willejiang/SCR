from go import *
torch.set_num_threads(2);torch.manual_seed(9301)
raw=json.load(open('data.json'));rows=raw['train'][:8]
for a in raw['train']+raw['test']:
    assert all(1<=len(sp)<=12 for sp in a['spans'])
    assert len(a['w'])<=M
    assert all(0<=h<len(a['w']) for h in a['h'])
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
    data=(torch.randn(8,M,D),torch.randn(8,M,128),torch.arange(M)[None]<torch.tensor([len(a['w']) for a in rows])[:,None],tag('r'),tag('h'),tag('B'),tag('C'))
reader=Reader('C')
for seed in [9101,9102]:
    load_d(seed,'cpu')
    reader.load_state_dict(torch.load(f'C{seed}.pt',map_location='cpu',weights_only=True)['reader'])
for k in 'ABCD':
    m=Grain(k);loss,hit,rec=m.step(*data)
    loss.backward()
    assert all(torch.isfinite(p.grad).all() for p in m.parameters() if p.grad is not None)
    if k!='A':assert m.route[0].weight.grad.norm()>0
    print(k,sum(p.numel() for p in m.parameters()),sum(p.numel() for n,p in m.named_parameters() if n.startswith(('unpack','roles','keys','queries'))))
    m.eval();z,r,p,g,v=m.encode(*data[:3])[0]
    assert not (g*prev(g)).any() and not g[:,-1].any()
    assert not z[prev(g).bool()].any() and not z[:,:,128:][~g.bool()].any()
    assert not r[prev(g).bool()].any() and not p[prev(g).bool()].any()
    a=m.decode(z,r,p,g,v)
    assert torch.equal(a[2],m.decode(z,r*0,p*0,g,v)[2])
    d=evaluate(m,data,rows,reader,torch.randn(80,128).half())
    assert d['out'].shape==(8,30,2) and d['lex'].shape==(8,30,12)
print('OK')
