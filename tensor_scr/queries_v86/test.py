from go import *
torch.set_num_threads(4)
torch.manual_seed(86)
for m in [Reader(),Think()]:print(type(m).__name__,sum(v.numel() for v in m.parameters()))
rows=json.load(open('data.json'))['train'][:3]
assert not set(r['sid'] for r in json.load(open('data.json'))['train'])&set(r['sid'] for r in json.load(open('data.json'))['test'])
f=Path('../reason_v5/qwen/model.safetensors')
if f.exists():
    q=Qwen(f,'cpu')
    a=Reader();m=Think()
    h,_,cache=q.start(rows)
    x,c=q.prepare(rows)
    t,y=teacher(q,rows,8)
    v=q.e[y[:,:2]]
    out1,c1=a.run(q,v,cache)
    off,c2=a.run(q,v,cache,True)
    assert torch.allclose(off['E'][0],off['E'][1],atol=1e-4)
    _,c3=q.block(v,cache)
    for L,R in zip(c1[2],c3[2]):
        for j,k in zip(L,R):torch.testing.assert_close(j,k,atol=1e-4,rtol=1e-4)
    z,_,_,ck=m.emit(q,x,c,a)
    assert z.shape==(3,2,D) and ck[2][0][0].shape[2]==cache[2][0][0].shape[2]
    for L,R in zip(ck[2],cache[2]):
        for j,k in zip(L,R):torch.testing.assert_close(j,k,atol=2e-4,rtol=1e-4)
    for mode in 'CDE':
        res=assess(q,a,rows,t,y,m,mode)
        assert torch.isfinite(res['kl']).all()
        assert torch.equal(res['ids'],assess(q,a,rows,t*0,y*0,m,mode)['ids'])
    seq=m.roll(q,x,c,a,3)
    torch.autograd.grad(seq[-1][0].sum(),seq[0][1])
    print('24 layer cache, scratch masks, suffix isolation, BPTT pass')
