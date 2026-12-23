from run import *
torch.set_num_threads(2);torch.manual_seed(100)
raw=json.load(open('data.json'))
assert not {tuple(a['ids']) for a in raw['train']}&{tuple(a['ids']) for a in raw['test']}
for a in raw['train']+raw['test']:
    assert len(a['w'])<=30 and len(a['ids'])<=90 and len(a['w'])==len(a['spans'])
    assert all(0<=j<len(a['w']) for j in a['h'])
b=3
h=torch.randn(b,25,30,D).half();c=torch.randn(b,30,128);v=torch.arange(30)[None]<torch.tensor([12,22,30])[:,None]
r=torch.randint(0,8,(b,M));p=torch.randint(0,10,(b,M));t=torch.full((b,2),-1)
e=Layers('E').eval();s=Layers('S').eval()
s.load_state_dict({k:x.expand(2,-1).clone() if k=='alpha' else x for k,x in e.state_dict().items()})
for a,d in zip(s.encode(h,c,v)[0],e.encode(h,c,v)[0]):torch.testing.assert_close(a,d,atol=3e-5,rtol=1e-4)
for k in ARMS:
    model=Layers(k)
    loss,hit,rec=model.step(h,c,v,r,p,t,t);loss.backward()
    assert loss.isfinite() and hit.shape==(b,)
    if k in 'ES':assert (model.alpha.grad.norm(dim=1)>0).all()
    else:assert torch.equal(model.mixture(h)[0],h[:,8*'ABCD'.index(k)].float())
    if k=='A':
        h1=h.clone();h1[:,1:]=0
        for a,d in zip(model.encode(h,c,v)[0],model.encode(h1,c,v)[0]):torch.testing.assert_close(a,d)
print('unit passed')
