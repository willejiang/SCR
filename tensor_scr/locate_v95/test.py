from run import *
raw=json.load(open('data.json'))
assert not {tuple(a['ids']) for a in raw['test']}&{tuple(a['ids']) for a in raw['train']}
for a in raw['test']:
    i,h,j=a['q'];assert a['h'][i]==h and j!=h and a['pos'][h]==a['pos'][j]
    assert len(a['w'])<=30 and len(a['ids'])<=90
torch.manual_seed(9101)
v=torch.ones(2,M,dtype=torch.bool)
r=torch.randint(0,8,(2,M));p=torch.randint(0,M,(2,M));t=torch.full((2,2),-1)
h=torch.randn(2,M,D);c=torch.randn(2,M,128)
b=[h,c,v,r,p,t,t,None,None,None,None,torch.randn(2,M,8),torch.randn(2,M,M)]
m=Grain('D1')
assert torch.allclose(m.step(*b[:7])[0],step(m,'C',h,b)[0])
for k in ['B16','C','D']:
    loss,hit,rec=step(Direct() if k=='B16' else m,k,h,b);loss.backward()
    assert loss.isfinite() and hit.shape==(2,)
f=Path('../reason_v5/qwen/model.safetensors')
if f.exists():
    q=Qwen(f,'cpu')
    rows=raw['train'][:3];tape=[]
    def hook(i,x,n):
        if i==23:tape.append(x)
        return x
    y=q.start(rows,hook)[1][0][:,:M]
    x=tape[0];pool=torch.zeros(3,M,90)
    for i,a in enumerate(rows):
        for j,sp in enumerate(a['spans']):pool[i,j,[z+90-len(a['ids']) for z in sp]]=1/len(sp)
    q.begin=23;q.adapter=adapter()
    z=features(q,[None]*9+[F.pad(x,(0,0,90-x.shape[1],0)),pool],'E')
    assert torch.allclose(z,F.layer_norm(y,(D,)),atol=2e-4)
    z[:,:,2].sum().backward();assert q.adapter[1].weight.grad.norm()>0
print('unit passed')
