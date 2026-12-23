from net import *
torch.manual_seed(82)
for arm in 'BC':
    m=Net(arm)
    t=batch(6,8,5,test=True)
    z,y,a,s=o=m(*t[:3])
    assert z.shape==y.shape==(6,4,64) and s.shape==(6,2)
    assert a.shape==(6,4 if arm=='B' else 1,36)
    for v in [*z.split([32,16,16],-1),*y.split([32,16,16],-1),a]:
        assert (v>=0).all() and torch.allclose(v.sum(-1),torch.ones_like(v[...,0]),atol=1e-5)
    assert torch.autograd.grad(ce(y,t.end),z,retain_graph=True)[0].norm()>0
    loss(m,o,t).backward()
    assert all(v.grad is not None and torch.isfinite(v.grad).all() for v in m.parameters())
    with torch.no_grad():
        pref=m.prefix(*t[:3])
        alt=m.step(torch.cat([pref,z[:,None]],1))
        flip=m(t.x.flip(2),t.event,t.ask)
        forced=m(*t[:3],z=z)
        for u,v in [(alt[0],y),(alt[1],s[:,1]),(alt[2],a),(flip[0],z),(flip[1],y),(forced[1],y),
                    (flip[2][:,:,:32].reshape(6,-1,8,4).flip(-1).flatten(2),a[:,:,:32])]:
            torch.testing.assert_close(u,v,atol=1e-5,rtol=1e-5)
        cache=None
        for x in pref.split(1,1):_,cache=m.append(x,cache)
        torch.testing.assert_close(m.step(z[:,None],cache)[0],y,atol=1e-5,rtol=1e-5)
    print(arm,sum(v.numel() for v in m.parameters()),'pass')
