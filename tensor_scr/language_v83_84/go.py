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
def labels(rows):return torch.tensor([r['gold'] for r in rows],device='cuda')
@torch.no_grad()
def prefill(q,rows):
    packs=[q.start(rows[j:j+16])[:2] for j in range(0,len(rows),16)]
    return torch.cat([u for u,f in packs]),tuple(torch.cat([f[k] for u,f in packs]) for k in range(3))
def align(q,m,rows,rate):
    h,f,c=q.start(rows)
    scores=q.logits(h)
    base=q.soft(scores)
    r,p,g=m(h,f)
    z=build(base,f,p,g*rate,'trained')
    ref,_=q.step(q.e[scores.argmax(-1)][:,None],c)
    u,_=q.step(z,c)
    teacher=q.logits(ref).softmax(-1)
    kl=F.kl_div(q.logits(u).log_softmax(-1),teacher,reduction='batchmean')
    return set_loss(p,labels(rows))+kl,kl,g
def fit(q,rows,seed,smoke,pack=None):
    torch.manual_seed(seed)
    model=Adapter().cuda()
    opt=torch.optim.AdamW(model.parameters(),lr=.003)
    start=0
    path=out/f's{seed}.pt'
    if smoke:
        rows=rows[:8];h,f=prefill(q,rows)
        v,kl,g=align(q,model,rows,.3)
        v.backward()
        assert torch.isfinite(v) and model.gate.weight.grad.norm()>0
        print('gradient',seed,float(kl.detach()),float(model.gate.weight.grad.norm()))
    else:
        h,f=pack
        if path.exists():
            st=torch.load(path,map_location='cpu',weights_only=True)
            model.load_state_dict(st['model']);opt.load_state_dict(st['opt'])
            torch.set_rng_state(st['cpu']);torch.cuda.set_rng_state(st['gpu']);start=st['step']
    gold=labels(rows)
    begin=time.time()
    for step in range(start+1,(400 if smoke else 600)+1):
        opt.zero_grad(set_to_none=True)
        if smoke or step<=480:
            idx=torch.arange(8) if smoke else torch.randint(len(rows),(64,))
            _,p,_=model(h[idx],tuple(x[idx] for x in f))
            v=set_loss(p,gold[idx])
        else:
            opt.param_groups[0]['lr']=.0006
            idx=torch.randint(len(rows),(8,)).tolist()
            v,kl,g=align(q,model,[rows[i] for i in idx],min(1.,(step-480)/60))
        v.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        if smoke and step%10==0:
            hit=int(exact(p,gold).sum())
            print('gate',seed,step,hit,float(v.detach()))
            if hit==8 and float(v.detach())<.2:return
        if not smoke and step in [160,320,480,540,600]:
            print('fit',seed,step,float(v.detach()),round(time.time()-begin,2),'' if step<=480 else (float(kl.detach()),float(g.mean().detach())))
            torch.save(dict(model=model.state_dict(),step=step,opt=opt.state_dict(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),path.with_suffix('.tmp'))
            os.replace(path.with_suffix('.tmp'),path)
            if step==480:torch.save(model.state_dict(),out/f'anchors{seed}.pt')
    if smoke:raise RuntimeError('failed smoke')
    return model.eval()
@torch.no_grad()
def rollout(q,m,rows,mode,teacher=False):
    h,f,c=q.start(rows)
    gold=labels(rows)
    orig=torch.tensor([r['suffix'] for r in rows],device='cuda')
    xx=[]
    for j in range(8):
        s=q.logits(h)
        ids=s.argmax(1)
        base=q.e[orig[:,j]].float() if teacher else q.soft(s)
        if mode in ('native','copy'):
            v=base if teacher else q.e[ids].float()
            z=v[:,None].expand(-1,1 if mode=='native' else 3,-1)
        elif mode=='soft':z=base[:,None].expand(-1,3,-1)
        else:
            r,p,g=m(h,f)
            z=build(base,f,p,g,mode)
        record={'ids':ids,'nll':F.cross_entropy(s,orig[:,j],reduction='none')}
        if m is not None:
            record.update(hit=exact(p,gold),ptr=p.argmax(2),confidence=p.max(2).values,gate=g[:,:,0])
        xx.append(record)
        h,c=q.step(z,c)
    return {k:torch.stack([x[k] for x in xx],1).cpu().tolist() for k in xx[0]}
@torch.no_grad()
def evaluate(q,m,rows,mode,name):
    result=[]
    for j in range(0,len(rows),12):
        b=rows[j:j+12]
        pred=rollout(q,m,b,mode)
        cond=rollout(q,m,b,mode,True)
        result.extend([dict(**{k:v[i] for k,v in pred.items()},tf=cond['nll'][i]) for i in range(len(b))])
    json.dump(result,open(out/f'{name}.json','w'))
    print('evaluated',name,len(result))
if __name__=='__main__':
    torch.set_num_threads(2)
    out.mkdir(exist_ok=True)
    q=fetch()
    d=json.load(open('data.json'));train=d['train']
    a=rollout(q,None,train[:8],'native');b=rollout(q,None,train[:8],'copy')
    print('copy check',sum(u==v for u,v in zip(a['ids'],b['ids'])))
    seeds=[8401,8402]
    for s in seeds:fit(q,train,s,True)
    pack=prefill(q,train)
    models={s:fit(q,train,s,False,pack) for s in seeds}
    for mode in ['native','copy','soft']:evaluate(q,None,d['test'],mode,mode)
    for s,m in models.items():
        for mode in ['trained','swap','flat','full']:evaluate(q,m,d['test'],mode,mode+str(s))
        m.load_state_dict(torch.load(out/f'anchors{s}.pt',weights_only=True))
        evaluate(q,m,d['test'],'trained','anchors'+str(s))
    print('peak',torch.cuda.max_memory_allocated())
