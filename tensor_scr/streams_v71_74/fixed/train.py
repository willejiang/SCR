from nets import *
import os,time,random
from pathlib import Path
out=Path('artifacts')
seeds=[7001,7002]
def init(a,s,dev):
    torch.manual_seed(s)
    m=Demo() if a=='demo' else Stream(a)
    if a not in ('joint','split','demo'):
        ck=torch.load(f'base{s}.pt',map_location='cpu',weights_only=True)
        missing,extra=m.load_state_dict(ck['weights'],strict=False)
        assert not extra and all(k.startswith(('h','serial','mask','pos')) for k in missing)
    return m.to(dev)
def get(a,n,s,dev):
    return pack(demos('train',n,s) if a=='demo' else batch(a,n,depth(a),s),dev)
def demo(m,b):
    keys,y=b
    query=keys.gather(1,y)
    scores=m(query,keys,torch.ones_like(keys))
    return F.cross_entropy(scores.flatten(0,1),y.flatten()),(scores.argmax(-1)==y).all(1)
@torch.no_grad()
def check(m,b,a):
    if a=='demo':return int(demo(m,b)[1].sum())
    x,o,g=b
    z,h=m.start(x);pred=[predict(h)];hist=[]
    for pkt in o:
        new,_=m.step(z,pkt,hist)
        hist.append(z);z=new
        pred.append(predict(m.readout(z)))
    return int((torch.stack(pred)==g).all(-1).all(0).sum())
def fit(a,s,smoke=False):
    start=time.monotonic()
    m=init(a,s,'cuda')
    lr=.003 if a in ('joint','split','demo') or smoke else .00045
    opt=torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=.001,fused=True)
    gen=torch.Generator().manual_seed(s)
    b=get(a,8 if smoke else 16384,73033 if smoke else s*71,'cuda')
    steps=600 if smoke else (1200 if a in ('joint','split') else 300)
    file=out/f'{a}{s}.pt'
    first=0
    if not smoke and file.exists():
        ck=torch.load(file,map_location='cpu',weights_only=True)
        m.load_state_dict(ck['weights']); opt.load_state_dict(ck['opt'])
        torch.set_rng_state(ck['cpu']);torch.cuda.set_rng_state(ck['gpu']);gen.set_state(ck['rng']);first=ck['step']
    for i in range(first+1,steps+1):
        if not smoke:opt.param_groups[0]['lr']=lr*(1 if i<=.75*steps else .25)
        if smoke:bb=b
        else:
            j=torch.randint(16384,(128,),generator=gen).cuda()
            bb=(b[0][j],b[1][j]) if a=='demo' else (b[0][j],b[1][:,j],b[2][:,j])
        opt.zero_grad(set_to_none=True)
        v=demo(m,bb)[0] if a=='demo' else m.objective(bb)
        v.backward()
        grad=torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        if i==1:
            assert torch.isfinite(grad) and grad>0 and torch.isfinite(v)
            print('gradient',a,float(grad),float(v))
        opt.step()
        if smoke and i%25==0:
            if check(m,b,a)==8:
                print('pass',a,i,8,float(v.detach()));return
        if not smoke and i%150==0:
            assert torch.isfinite(v)
            torch.save(dict(weights=m.state_dict(),step=i,opt=opt.state_dict(),rng=gen.get_state(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),file.with_suffix('.tmp'))
            os.replace(file.with_suffix('.tmp'),file)
            print('fit',a,s,i,round(float(v.detach()),6),round(time.monotonic()-start,1),sum(p.numel() for p in m.parameters()))
    if smoke:raise RuntimeError('failed smoke '+a)
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    for group in [arms[:5],arms[5:7],arms[7:8],arms[8:]]:
        for a in group:fit(a,7001,True)
        for a in group:
            for s in seeds:fit(a,s)
