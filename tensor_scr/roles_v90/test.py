from go import *
torch.manual_seed(9000);torch.set_num_threads(3)
raw=json.load(open('data.json'));tr=raw['train'];te=raw['test']
for x in tr+te:
    assert len(x['w'])<=L
    f=x.get('focus',[]);w=x['w']
    if x['tag']=='coord':
        u,v=f[1:3]
        assert w[u].isdigit() and w[v].isdigit() and w[f[0]]=='point'
        if x['fmt']:assert w[u-2]=='x' and w[v-2]=='y'
    if x['tag']=='voice':assert w[f[0]]!='by' and w[f[1]]!='was' and x['r'][f[0]]==2
    if x['tag']=='attr':assert x['h'][f[0]]==f[2] and x['h'][f[1]]==f[3]
for k in ['attr','coord']:
    def keys(x):
        f=x['focus'];w=x['w']
        if k=='attr':return [(w[f[i]],w[f[i+2]]) for i in (0,1)]
        return [(w[f[1]],w[f[2]])]
    pool=lambda t:{p for x in t if x['tag']==k for p in keys(x)}
    assert not pool(tr)&pool(te)
items=[tr[i] for i in smoke_ids(tr)]
file=Path('../reason_v5/qwen/model.safetensors')
if file.exists():
    assert hashlib.sha256(file.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
    b=cache(Qwen(file,'cpu'),items)
else:
    def pad(k):return torch.tensor([x[k]+[0]*(L-len(x[k])) for x in items])
    b=[torch.randn(8,L,D),torch.randn(8,L,D),torch.arange(L)[None,:]<torch.tensor([len(x['w']) for x in items])[:,None],pad('z'),pad('y'),pad('r'),pad('h')]
for k in 'ABCDEF':
    m=Codec(k)
    loss,hit,lex=m.loss(*b)
    loss.backward()
    assert all(torch.isfinite(p.grad).all() for p in m.parameters() if p.grad is not None)
    v=assess(m,b,items,torch.randn(20,D))
    assert np.array_equal(v['out'][b[2]],v['permuted'][b[2]])
    print('unit',k,sum(p.numel() for p in m.parameters() if p.grad is not None))
print('data, gradient, permutation and intervention shapes pass')
