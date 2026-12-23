from net import *
import hashlib,time,os,sys
out=Path('artifacts')
def fetch():
    import requests
    f=Path('model.safetensors')
    if not f.exists():
        url='https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/resolve/7ae557604adf67be50417f59c2c2f167def9a775/model.safetensors'
        for retry in range(3):
            try:
                with requests.get(url,stream=True,timeout=120) as r:
                    r.raise_for_status()
                    with f.open('wb') as fp:
                        for b in r.iter_content(2**20):fp.write(b)
                break
            except Exception as e:print(type(e).__name__)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
    return Qwen(f,'cuda')

@torch.no_grad()
def teacher(q,rows,n,real=False):
    h,_,c=q.start(rows)
    seq=[h];ids=[]
    if real:ref=torch.tensor([r['suffix'] for r in rows],device=h.device)
    for j in range(n):
        token=ref[:,j] if real else q.logits(h).argmax(1)
        ids.append(token)
        h,c=q.step(q.e[token][:,None],c)
        seq.append(h)
    return torch.stack(seq,1),torch.stack(ids,1)


def save(name,m,opt,step):
    file=out/(name+'.pt')
    torch.save(dict(model=m.state_dict(),opt=opt.state_dict(),step=step,cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),file.with_suffix('.tmp'))
    os.replace(file.with_suffix('.tmp'),file)

def run(q,rows,t,y,arm,seed,smoke):
    torch.manual_seed(seed)
    reading=arm=='reader'
    name=f'{arm}{seed}'
    m=Think(arm).cuda()
    opt=torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.01)
    path=out/(name+'.pt')
    start=0
    if path.exists() and not smoke:
        v=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(v['model']);opt.load_state_dict(v['opt']);start=v['step']
        torch.set_rng_state(v['cpu']);torch.cuda.set_rng_state(v['gpu'])
    g=torch.Generator().manual_seed(seed)
    total=160 if smoke else 120
    batches=torch.randint(len(rows),(total,8 if reading else 6),generator=g)
    tic=time.time()
    for i in range(start,total):
        idx=list(range(8)) if smoke else batches[i].tolist()
        b=[rows[j] for j in idx]
        target=t[idx]
        ids=y[idx]
        opt.zero_grad(set_to_none=True)
        x,cache=q.prepare(b)
        n=3 if not smoke or i==0 else 1
        seq=m.roll(q,x,cache,n)
        loss=0
        for j,(scores,z,p,u,d) in enumerate(seq):
            v=target[:,4*j:4*j+4]
            cur=kl(scores,q.logits(v)).mean()+.25*(1-cos(u,v)).mean()
            if arm in 'DE':cur=cur+.5*min(1.,(i+1)/40)*diversity(d,ids[:,4*j:4*j+4])
            if smoke and i>0:cur=.1*cur+F.cross_entropy(scores.flatten(0,1),ids[:,:4].flatten())
            loss=loss+cur/n
        hit=(seq[0][0].argmax(-1)==ids[:,:4]).all(1)
        loss.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        if i==0:
            if arm in 'BCE':assert m.mix.grad.norm()>0
            check=m.state if reading else (m.delta[-1].weight if arm=='late' else m.queries)
            assert torch.isfinite(loss) and check.grad.norm()>0
            print('gradient',name,float(norm),float(check.grad.norm()))
        opt.step()
        if smoke and (i+1)%10==0:
            print('gate',name,i+1,int(hit.sum()),float(loss.detach()))
            if hit.all():return
        if not smoke and ((i+1)%60==0 or i+1==total):
            save(name,m,opt,i+1)
            print('fit',name,i+1,round(float(loss.detach()),3),round(time.time()-tic,2))
    if smoke:raise RuntimeError('smoke gate failed')
    return m.eval()


import numpy as np
@torch.no_grad()
def assess(q,m,rows,t,y):
    x,c=q.prepare(rows)
    seq=m.roll(q,x,c,3)
    s,z,p,u,d=[torch.stack(v,1) for v in zip(*seq)]
    a=dict(ids=s.argmax(-1),ref=y,ptr=p,kl=kl(s,q.logits(t[:,:12]).reshape_as(s)))
    for key,v in [('cos',z),('res',d)]:
        h=F.normalize(v,dim=-1)
        a[key]=(h@h.transpose(-1,-2))[:,:,torch.triu(torch.ones(4,4,dtype=torch.bool,device=h.device),1)]
    for edit in ['repeat']+(['shuffle','zero12','cut'] if m.arm in 'BCE' else [])+(['meanonly','noS'] if m.arm in 'DE' else []):
        v=torch.stack([b[0] for b in m.roll(q,x,c,3,edit)],1)
        a[edit]=v.argmax(-1)
        a[edit+'kl']=kl(v,q.logits(t[:,:12]).reshape_as(v))
    _,_,c=q.start(rows)
    forced=[]
    for j in range(2):
        w,_,_,c=m.emit(q,q.e[y[:,j*4:j*4+4]],c)
        forced.append(q.logits(w).argmax(-1))
    a['forced']=torch.stack(forced,1)
    return {k:v.cpu() for k,v in a.items()}
@torch.no_grad()
def sem(q,m,rows):
    opts=torch.tensor([r['opts'] for r in rows],device=q.e.device)
    h,_,c=q.start(rows)
    ref=q.logits(q.step(q.e[opts[:,0,:1]],c)[0])
    x,c=q.prepare(rows)
    l=q.logits(m.emit(q,x,c)[0][:,1])
    return torch.stack([s.gather(1,opts[:,:,1]) for s in (ref,l)],1).cpu()
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    torch.set_num_threads(2)
    q=fetch();data=json.load(open('data.json'));train=data['train'];test=data['test']
    pairs=json.load(open('pairs.json'))
    sm=teacher(q,train[:8],12)
    seeds=[8701,8702]
    for s in seeds:
        for arm in 'ABCDE':run(q,train[:8],*sm,arm,s,True)
    print('all gates passed')
    def reference(rows):
        return tuple(torch.cat(z) for z in zip(*(teacher(q,rows[i:i+24],12) for i in range(0,len(rows),24))))
    tr=reference(train);te=reference(test)
    for s in seeds:
        for arm in 'ABCDE':
            model=run(q,train,*tr,arm,s,False)
            name=arm+str(s)
            data=[assess(q,model,test[i:i+12],te[0][i:i+12],te[1][i:i+12]) for i in range(0,len(test),12)]
            results={k:torch.cat([v[k] for v in data]).numpy() for k in data[0]}
            results['semantic']=torch.cat([sem(q,model,pairs[i:i+12]) for i in range(0,48,12)]).numpy()
            np.savez_compressed(out/(name+'.npz'),**results)
            print('eval',name,time.time())
    print('peak',torch.cuda.max_memory_allocated())
