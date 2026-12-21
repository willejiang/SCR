"""Independent, fixed-budget replication of v68 drift interventions."""
import time,json,os,random
from pathlib import Path
import torch
import numpy as np
from cases import *
from model import *
OUT=Path('artifacts')
SEEDS=(7001,7002,7003)
TASKS=[('test',s,512,70100) for s in ('mixed','noise','dense','repeat','reversal')]+[('novel',s,512,70200) for s in ('mixed','dense')]
STEPS=1200
def write(name,d): (OUT/(name+'.json')).write_text(json.dumps(d))
def setup(arm,seed):
    random.seed(seed);np.random.seed(seed);torch.manual_seed(seed)
    m=Net(arm).cuda()
    return m,torch.optim.AdamW(m.parameters(),lr=.003,weight_decay=.001,fused=True)
def now():
    torch.cuda.synchronize()
    return time.perf_counter()
def trainstep(m,opt,b,mode):
    opt.zero_grad(set_to_none=True)
    value=objective(m,b,mode)
    value.backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
    opt.step()
    return value.detach()
@torch.no_grad()
def rollout(m,b,mode):
    x,o,_=b
    z,h=m.start(x)
    pred=[predict(h)]
    gates=[]
    for obs in o:
        z,h,w=m.advance(z,obs,'soft')
        pred.append(predict(h)); gates.append(w)
    return torch.stack(pred),torch.stack(gates)

def smoke(arm,mode):
    b=pack(make('train',8,2,7000,'mixed'),'cuda')
    m,opt=setup(arm,7000)
    hist=[]
    for i in range(1,601):
        v=trainstep(m,opt,b,mode)
        if i==1:
            grads={k:float(p.grad.norm()) for k,p in m.named_parameters()}
            assert all(np.isfinite(g) for g in grads.values()) and min(grads[k+'.weight'] for k in ('q','k','v','gate','read','update.0'))>0
        if i%50==0:
            seq,_=rollout(m,b,mode)
            correct=int((seq==b[2]).all(-1).all(0).sum())
            hist.append([i,float(v),correct])
            if correct==8:break
    print('smoke',arm,mode,hist[-1],flush=True)
    return dict(curve=hist,grads=grads,passed=correct==8)

def fit(arm,mode,seed,dev):
    nm=arm+'_'+mode+str(seed)
    m,opt=setup(arm,seed)
    gen=torch.Generator().manual_seed(seed)
    x,o,y=pack(make('train',32768,2,seed*17,'training'),'cuda')
    target=OUT/(nm+'.pt')
    hist=[];start=0
    if target.exists():
        ck=torch.load(target,map_location='cpu',weights_only=True)
        m.load_state_dict(ck['weights']);opt.load_state_dict(ck['opt'])
        gen.set_state(ck['sampler']); torch.set_rng_state(ck['cpu_rng'])
        torch.cuda.set_rng_state(ck['gpu_rng']);random.setstate(ck['py_rng'])
        hist=ck['hist'];start=ck['step']
        if start==STEPS:return
    torch.cuda.reset_peak_memory_stats()
    t0=now()
    for i in range(start+1,STEPS+1):
        opt.param_groups[0]['lr']=.003 if i<=850 else .001 if i<=1100 else .0004
        idx=torch.randint(len(x),(192,),generator=gen).cuda()
        v=trainstep(m,opt,(x[idx],o[:,idx],y[:,idx]),mode)
        if i%300==0:
            assert torch.isfinite(v)
            pred,w=rollout(m,dev,mode)
            correct=(pred==dev[2]).all(-1).float().mean(1).tolist()
            hist.append([i,float(v),correct])
            torch.save(dict(weights=m.state_dict(),opt=opt.state_dict(),step=i,py_rng=random.getstate(),
                cpu_rng=torch.get_rng_state(),gpu_rng=torch.cuda.get_rng_state(),sampler=gen.get_state(),hist=hist),OUT/(nm+'.tmp'))
            os.replace(OUT/(nm+'.tmp'),target)
            print(nm,i,round(float(v),6),'dev1/8',round(correct[1],3),round(correct[8],3),flush=True)
    write(nm,dict(train_s=now()-t0,params=sum(p.numel() for p in m.parameters()),
                  peak_mib=torch.cuda.max_memory_allocated()/2**20,hist=hist))

@torch.no_grad()
def timed(m,b,mode):
    x,o,_=b
    obs=o[0].cpu()
    times=[];res=[]
    for i in list(range(12))+list(range(128)):
        z,_=m.start(x[i:i+1])
        t0=now()
        _,h,_=m.advance(z,obs[i:i+1].cuda(),mode)
        r=predict(h).cpu().numpy()
        times.append((now()-t0)*1e3)
        res.append(r)
    return np.array(times[12:]),np.vstack(res[12:])

def main():
    assert torch.cuda.is_available()
    torch.backends.cuda.matmul.allow_tf32=False
    OUT.mkdir(exist_ok=True)
    t0=now()
    jobs=[(a,t) for a in ARMS for t in MODES]
    smoke_path=OUT/'smoke.json'
    results=json.loads(smoke_path.read_text()) if smoke_path.exists() else {}
    for a,t in jobs:
        if a+t not in results:
            results[a+t]=smoke(a,t);write('smoke',results)
    if not all(v['passed'] for v in results.values()):
        print('gate failure. stopping');return
    dev=pack(make('dev',256,8,7080,'mixed'),'cuda')
    print('passed all gates, resetting',flush=True)
    for i,s in enumerate(SEEDS):
        for a,t in jobs[2*i:]+jobs[:2*i]:fit(a,t,s,dev)
    for split,style,n,rng in TASKS:
        name=split+'_'+style
        sample=make(split,n,32,rng,style)
        b=pack(sample,'cuda')
        np.savez_compressed(OUT/(name+'.npz'),x=sample[0],obs=sample[1],gold=sample[2])
        for i,s in enumerate(SEEDS):
            for a,t in jobs[2*i:]+jobs[:2*i]:
                nm=a+'_'+t+str(s)
                m,_=setup(a,s)
                m.load_state_dict(torch.load(OUT/(nm+'.pt'),weights_only=True,map_location='cpu')['weights'])
                m.eval()
                data={}
                for ev in ('soft',):
                    p,w=rollout(m,b,ev)
                    data[ev]=p.cpu().numpy().astype(np.int8)
                    data[ev+'_att']=w.cpu().numpy().astype(np.float16)
                    if name=='test_dense':
                        data[ev+'_ms'],data[ev+'_serial']=timed(m,b,'soft')
                np.savez_compressed(OUT/(name+'_'+nm+'.npz'),**data)
        print('locked',name,flush=True)
    write('done',dict(seconds=now()-t0,seeds=SEEDS,torch=torch.__version__,gpu=torch.cuda.get_device_name()))
if __name__=='__main__':main()
