from net import *
torch.manual_seed(123)
t=batch(6,8,88,test=True)
for a in 'ABCD':
    m=Net(a)
    o=m(*t[:3])
    assert o[0].shape==o[1].shape==(6,4,64)
    assert torch.allclose(o[2].sum(-1),torch.ones_like(o[2].sum(-1)))
    loss(m,o,t).backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in m.parameters())
    with torch.no_grad():
        h,_=m.encode(t.x)
        c=None;parts=[]
        for x in t.x.split(2,1):
            p,c=m.encode(x,c);parts.append(p)
        assert torch.allclose(h,torch.cat(parts,1),atol=1e-5)
        alt=m(t.x,t.event*0,t.ask,z=o[0])
        assert torch.equal(o[1],alt[1])
        flip=m(t.x.flip(2),t.event,t.ask)
        assert torch.allclose(o[2].view(6,-1,8,4).flip(-1),flip[2].view(6,-1,8,4),atol=2e-5)
        assert torch.allclose(o[1],flip[1],atol=1e-5)
        row=t.x.flatten(1,2)[torch.arange(6),t.addr]
        assert np.array_equal(row[:,:32].argmax(1).numpy()+t.info[:,3],ids(t.end)[:,1,0].numpy())
    print(a,sum(p.numel() for p in m.parameters()),'pass')
