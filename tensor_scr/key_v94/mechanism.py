"""Offline unit tests: determine what the edit objective can train without fitting parameters."""
from go import *
torch.set_num_threads(2);torch.manual_seed(9405)
raw=json.load(open('data.json'));rows=raw['train'][:64]
def tag(k):return torch.tensor([a[k]+[0]*(M-len(a[k])) for a in rows])
r=tag('r');p=tag('h');v=torch.arange(M)[None]<torch.tensor([len(a['w']) for a in rows])[:,None]
h=torch.randn(*v.shape,D);c=torch.randn(*v.shape,128)
for arm in 'ABCD':
    torch.manual_seed(9412);m=Grain(arm+'1')
    u=m.encode(h,c,v)[0]
    a,b,_=m.decode(*u)
    for op in 'RP':
        tg=tag(op)[:,:2]
        assert ((tg<0).sum(1)!=1).all()
        eligible=tg[:,0]>=0
        loss=m.objective(u,op,tg,r,p)
        weight=v.float()*.25
        weight.scatter_(1,tg.clamp_min(0),1.)
        weight=weight*tail(eligible)
        same=(F.cross_entropy(a.transpose(1,2),r,reduction='none')*weight).sum()/v.sum()
        same=same+(F.cross_entropy(b.transpose(1,2),p,reduction='none')*weight*(r>0)).sum()/(r>0).sum()
        grads=torch.autograd.grad(loss-same,[m.rel[1].weight,m.route[0].weight],retain_graph=True)
        print(arm,op,'abs difference',float((loss-same).abs().detach()),'max gradient differences',*[float(t.abs().max()) for t in grads])
        if arm=='D' or (arm=='C' and op=='P'):
            assert abs(loss-same)<1e-5 and all(t.abs().max()<1e-5 for t in grads)
        if arm in 'BD' and op=='R':
            assert torch.equal(m.decode(*m.edit(u,op,tg))[1],b)
        edited=m.edit(u,op,tg)
        for j in (1,2):assert torch.equal(edited[j][~eligible],u[j][~eligible])
print('No training. D both operations and C pointer exchange equivalent to reweighted reconstruction.')
