from go import *
torch.set_num_threads(5)
torch.manual_seed(87)
data=json.load(open('data.json'))
assert not set(r['sid'] for r in data['train'])&set(r['sid'] for r in data['test'])
rows=data['train'][:2]
for k in 'ABCDE':print(k,sum(v.numel() for v in Think(k,Port()).parameters()))
f=Path('../reason_v5/qwen/model.safetensors')
if f.exists():
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
    q=Qwen(f,'cpu')
    x,c=q.prepare(rows)
    t,y=teacher(q,rows,12)
    p=Port()
    m=Think('C',p)
    assert p.diagnose(q,x,c,y[:,0],'oracle').shape==(2,3,D)
    with torch.no_grad():m.use[-1].weight.normal_(0,.01)
    assert not torch.allclose(m.emit(q,x,c)[0],m.emit(q,x,c,'swap')[0])
    a=m.roll(q,x,c,3)
    assert a[0][1].shape==(2,4,896)
    grad=torch.autograd.grad(a[-1][0].square().mean(),(a[0][1],m.up[-1].weight))
    assert all(torch.isfinite(g).all() and g.norm()>0 for g in grad)
    _,_,cache=q.start(rows)
    for block in [x,a[0][1].detach()]:
        _,_,_,nextc=m.emit(q,block,c)
        _,pure=q.block(block,c)
        for L,R in zip(nextc[2],pure[2]):
            for j,k in zip(L,R):torch.testing.assert_close(j,k,atol=2e-4,rtol=1e-4)
        c=nextc
    r=assess(q,m,rows,t,y)
    assert r['forced'].shape==(2,2,4)
    assert torch.equal(r['ids'],assess(q,m,rows,t*0,y*0)['ids'])
    assert all(torch.isfinite(v).all() for v in r.values())
    assert torch.isfinite(joint(a[0][0],y[:,:4]))
    assert sem(q,m,json.load(open('pairs.json'))[:4]).shape==(4,5,2)
    for k in 'ABDE':
        v=Think(k,p)
        b=v.roll(q,x,q.prepare(rows)[1],1)
        assert b[0][0].shape[:2]==(2,4)
        assert torch.isfinite(b[0][0]).all()
    print('cache, masks, labels, BPTT, semantic, intervention shapes pass')
