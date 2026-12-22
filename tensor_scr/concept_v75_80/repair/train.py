from core import *
import os,time
out=Path('artifacts')
def fit(arm,s,smoke,ctor=Model,make=data,loss=objective,score=accuracy,steps=1800):
    t=time.time();torch.manual_seed(s)
    m=ctor(arm).cuda()
    opt=torch.optim.AdamW(m.parameters(),lr=.003,weight_decay=.001,fused=True)
    gen=torch.Generator().manual_seed(s)
    b=make(8 if smoke else 16384,7500 if smoke else s+500,arm=arm).cuda()
    fn=out/f'{arm}{s}.pt'
    first=0
    if not smoke and fn.exists():
        ck=torch.load(fn,map_location='cpu',weights_only=True)
        m.load_state_dict(ck['weights']);opt.load_state_dict(ck['opt']);first=ck['step']
        gen.set_state(ck['rng']);torch.set_rng_state(ck['cpu']);torch.cuda.set_rng_state(ck['gpu'])
    for i in range(first+1,(700 if smoke else steps)+1):
        if not smoke:opt.param_groups[0]['lr']=.003 if i<=steps*.7 else .0006
        opt.zero_grad(set_to_none=True)
        y=b if smoke else b[:,torch.randint(b.shape[1],(128,),generator=gen).cuda()]
        v=loss(m,y,not smoke and i<steps//5)
        v.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        if i==1:
            assert torch.isfinite(norm) and norm>0 and torch.isfinite(v)
            print('grad',arm,s,float(norm),float(v.detach()))
        opt.step()
        if smoke and i%50==0:
            good=int(score(m,b).sum());print('smoke',arm,i,good)
            if good==8:return
        if not smoke and (i%300==0 or i==steps):
            assert torch.isfinite(v)
            torch.save(dict(step=i,weights=m.state_dict(),opt=opt.state_dict(),rng=gen.get_state(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),fn.with_suffix('.tmp'))
            os.replace(fn.with_suffix('.tmp'),fn)
            print('fit',arm,s,i,round(float(v.detach()),5),round(time.time()-t,2))
    if smoke:raise RuntimeError('gate '+arm)
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    for a in ['ref','plain','state']:fit(a,7501,True)
    for a in ['ref','plain','state']:
        for s in [7501,7502]:fit(a,s,False)
