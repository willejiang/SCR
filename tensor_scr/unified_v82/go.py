from net import *
import time,os
from pathlib import Path
out=Path('artifacts')
def run(arm,s,smoke):
    torch.manual_seed(s)
    m=Net(arm).cuda()
    opt=torch.optim.AdamW(m.parameters(),lr=.003,fused=True)
    path=out/f'{arm}{s}.pt'
    start=0
    if not smoke and path.exists():
        state=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(state['weights']);opt.load_state_dict(state['opt'])
        torch.set_rng_state(state['cpu']);torch.cuda.set_rng_state(state['gpu']);start=state['step']
    fixed=batch(8,8,82000,'cuda')
    begin=time.time()
    for step in range(start+1,(400 if smoke else 1200)+1):
        t=fixed if smoke else batch(64,[4,8,12,16][step%4],s*10000+step,'cuda')
        opt.zero_grad(set_to_none=True)
        o=m(*t[:3]);v=loss(m,o,t)
        v.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        if step==1:assert torch.isfinite(v) and m.head[0].weight.grad.norm()>0 and m.k.weight.grad.norm()>0
        opt.step()
        if smoke and step%20==0:
            with torch.no_grad():
                z,y,_,stop=m(*t[:3])
                score=int((exact(z,t.motion)&exact(y,t.end)&(stop[:,0]<0)&(stop[:,1]>0)).sum())
                print('gate',arm,s,step,score)
                if score==8:return
        elif not smoke and step%300==0:
            torch.save(dict(weights=m.state_dict(),opt=opt.state_dict(),step=step,cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),path.with_suffix('.tmp'))
            os.replace(path.with_suffix('.tmp'),path)
            print('fit',arm,s,step,float(v.detach()),int(exact(o[1],t.end).sum()),round(time.time()-begin,2))
    if smoke:raise RuntimeError('failed gate')
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    for smoke in [True,False]:
        for arm in 'BC':
            for seed in [8201,8202]:run(arm,seed,smoke)
