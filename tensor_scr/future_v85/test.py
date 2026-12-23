from go import *
torch.manual_seed(8500);torch.set_num_threads(4)
d=json.load(open('data.json'))
assert len(d['train'])==2048 and len(d['test'])==256
assert not ({x['sid'] for x in d['train']}&{x['sid'] for x in d['test']})
for k in (2,4):
    m=Future()
    h=torch.randn(2,D)
    z=m.emit(h,k)
    assert [v.shape[-1] for v in z]==[896,16,3]
    torch.testing.assert_close(m.translate(z,k),h[:,None].expand(-1,k,-1))
    torch.testing.assert_close(z[2].sum(2),torch.ones(2,3))
    print('shape and initialization',k)
path=Path('../reason_v5/qwen/model.safetensors')
if path.exists():
    q=Qwen(path,'cpu')
    rows=d['train'][:2]
    for k in (2,4):
        m=Future()
        t,y=teacher(q,rows,12)
        v,parts=objective(q,m,rows,t,k)
        v.backward()
        assert torch.isfinite(v) and all(p.grad is None or torch.isfinite(p.grad).all() for p in m.parameters())
        with torch.no_grad():
            m.mlp[-1].weight.normal_(0,.01)
            h,_,c=q.start(rows)
            steps=simulate(q,m,h,c,k,3)
            dummy=[dict(r,suffix=[0]*12) for r in rows]
            a,_,b=q.start(dummy)
            assert torch.equal(steps[-1][1],simulate(q,m,a,b,k,3)[-1][1])
            _,c2=q.advance(m.feedback(q,steps[0][0]),c,k)
            assert c2[2][0][0].shape[2]==c[2][0][0].shape[2]+3 and torch.equal(c2[1],c[1]+k)
            assert m.translate(steps[0][0],k).shape==(2,k,D)
            # A scoring-only decoder cannot change subsequent steps.
            m.mid[-1].bias.add_(1)
            assert torch.equal(steps[-1][1],simulate(q,m,h,c,k,3)[-1][1])
        print('gradient, decoder isolation, no suffix leak and KV pass',k,parts)
