from go import *
raw=json.load(open('data.json'));tr=raw['train'];te=raw['test']
torch.manual_seed(9100);torch.set_num_threads(2)
for a in tr+te:
    assert len(a['w'])<=L
    if a['tag']=='coord':
        u,v=a['focus'][1:3];s=a['w']
        assert s[u].isdigit() and s[v].isdigit()
        if a['fmt']:assert (s[u-2],s[v-2])==('x','y')
for tag in ['coord','attr','pair']:
    def keys(data):
        for a in data:
            if a['tag']!=tag:continue
            w=a['w'];f=a['focus']
            if tag=='attr':
                for i in range(2):yield (w[f[i]],w[f[i+2]])
            elif tag=='pair':yield w[2]
            else:yield (w[f[1]],w[f[2]])
    assert not set(keys(tr))&set(keys(te))
items=[tr[i] for i in smoke_ids(tr)]
p=Path('../reason_v5/qwen/model.safetensors')
if p.exists():
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
    q=Qwen(p,'cpu')
else:
    q=type('Toy',(),{'e':torch.randn(152000,D)})()
prepare(q,tr,te)
if p.exists():b=cache(q,items)
else:
    def tag(k):return torch.tensor([a[k]+[0]*(L-len(a[k])) for a in items])
    b=[torch.randn(8,L,D),tag('index'),torch.arange(L)[None,:]<torch.tensor([len(a['w']) for a in items])[:,None],tag('z'),tag('y'),tag('r'),tag('h')]
pair=torch.tensor([[a['index'][2] for a in te if a['tag']=='probe'][:2]])
for a in 'ABCD':
    for l in '01':
        m=model(a+l,'cpu')
        loss,_,_=m.loss(*b);loss.backward()
        assert all(torch.isfinite(x.grad).all() for x in m.parameters() if x.grad is not None)
        assert m.order.weight.grad.norm()>0
        c=m.content(pair)[0]
        assert (torch.allclose(c[0],c[1],atol=1e-5))==(a=='A')
        d=assess(m,b,items,None)
        assert np.array_equal(d['permuted'][b[2]],d['out'][b[2]])
        print(a+l,sum(x.numel() for x in m.parameters() if x.grad is not None))
