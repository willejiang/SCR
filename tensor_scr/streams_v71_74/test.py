from train import *
torch.set_num_threads(1)
for a in arms:
    b=get(a,8,73033,'cpu')
    m=init(a,7001,'cpu')
    if a!='demo':
        x,o,g=b
        assert x.shape==(8,2,4) and g.shape==(depth(a)+1,8,10)
        z,_=m.start(x);zz,w=m.step(z,o[0],[])
        assert zz.shape==(8,2,64) and w.shape==(8,2,1)
        if a=='cont':assert torch.equal(zz,m.advance(z,o[0],'soft')[0])
        if a in ('joint','split'):assert (o[0,:,0]==3).any()
        if a in ('combo','local'):assert torch.equal(zz[...,32:],z[...,32:])
        assert torch.allclose(m.step(z.flip(1),o[0],[])[0],zz.flip(1),atol=1e-5)
    v=demo(m,b)[0] if a=='demo' else m.objective(b)
    v.backward()
    assert torch.isfinite(v) and all(torch.isfinite(p.grad).all() for p in m.parameters() if p.grad is not None)
    print(a,'check',check(m,b,a))
