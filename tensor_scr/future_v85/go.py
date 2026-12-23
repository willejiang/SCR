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

def observe(q,m,z,k,ref):
    scores=q.logits(m.translate(z,k))
    target=q.logits(ref[:,:k])
    return kl(scores,target).mean(),scores.argmax(2),target.argmax(2)

def objective(q,m,rows,t,k):
    h,_,c=q.start(rows)
    vals=simulate(q,m,h,c,k,3)
    parts=[]
    for j,(z,end) in enumerate(vals):
        endpoint=t[:,k*(j+1)]
        # Boundary equivalence matters more than exact lexical choices.
        boundary=kl(q.logits(end),q.logits(endpoint)).mean()
        state=(1-F.cosine_similarity(end,endpoint)).mean()
        language=observe(q,m,z,k,t[:,k*j:])[0]
        parts.append(torch.stack([boundary,state,language]))
    parts=torch.stack(parts).mean(0)
    return parts[0]+.5*parts[1]+.35*parts[2],parts.detach().tolist()

def save(model,opt,name,step):
    path=out/(name+'.pt')
    torch.save(dict(model=model.state_dict(),opt=opt.state_dict(),step=step,cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),path.with_suffix('.tmp'))
    os.replace(path.with_suffix('.tmp'),path)

def smoke(q,rows,k):
    torch.manual_seed(8500+k);m=Future().cuda()
    t,_=teacher(q,rows,3*k)
    loss,parts=objective(q,m,rows,t,k);loss.backward()
    assert torch.isfinite(loss) and m.mlp[-1].weight.grad.norm()>0
    print('bptt',k,parts,float(m.mlp[-1].weight.grad.norm()))
    opt=torch.optim.AdamW(m.parameters(),lr=.003)
    # Fit the entire parallel decoded block, testing gradients through the
    # three-step feedback separately above. No use of held-out rows.
    for step in range(1,401):
        opt.zero_grad(set_to_none=True)
        z=m.emit(t[:,0],k)
        logits=q.logits(m.translate(z,k))
        y=q.logits(t[:,:k]).argmax(2)
        v=F.cross_entropy(logits.flatten(0,1),y.flatten())
        v.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        if step%20==0:
            # First offset already equals the teacher at initialization.
            hit=int((logits.argmax(2)==y).all(1).sum())
            print('gate',k,step,hit,float(v.detach()))
            if hit==len(rows):return
    raise RuntimeError('gate failed')

def fit(q,rows,t,seed):
    torch.manual_seed(seed)
    m=Future().cuda()
    opt=torch.optim.AdamW(m.parameters(),lr=.0015,weight_decay=.01)
    start=0
    path=out/f's{seed}.pt'
    if path.exists():
        d=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(d['model']);opt.load_state_dict(d['opt'])
        torch.set_rng_state(d['cpu']);torch.cuda.set_rng_state(d['gpu']);start=d['step']
    begin=time.time()
    for step in range(start+1,601):
        k=2 if step<=300 else 4
        local=(step-1)%300+1
        warm=local<=180
        opt.param_groups[0]['lr']=.0015 if warm else .0004
        opt.zero_grad(set_to_none=True)
        if warm:
            i=torch.randint(len(rows),(24,))
            j=torch.randint(13-k,(24,))
            ref=t[i[:,None],j[:,None]+torch.arange(k)]
            v,_,_=observe(q,m,m.emit(ref[:,0],k),k,ref)
            parts=[]
        else:
            idx=torch.randint(len(rows),(6,)).tolist()
            v,parts=objective(q,m,[rows[i] for i in idx],t[idx],k)
        v.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        if local in [90,180,240,300]:
            print('fit',seed,k,step,round(float(v.detach()),4),parts,round(time.time()-begin,2))
            save(m,opt,f's{seed}',step)
            if local in [180,300]:
                tag='warm' if warm else 'final'
                torch.save(m.state_dict(),out/f'{tag}{seed}k{k}.pt')
    return m

@torch.no_grad()
def evaluate(q,m,rows,k,mode):
    t,y=teacher(q,rows,12)
    real,orig=teacher(q,rows,12,True)
    h,_,cache=q.start(rows)
    # No reference argument enters simulate. Readouts only after rollout.
    states=simulate(q,m,h,cache,k,12//k,mode)
    result=[]
    for j,(z,end) in enumerate(states):
        i=j*k
        pred=q.logits(m.translate(z,k,mode))
        probs=q.logits(t[:,i:i+k])
        anchor=t[:,i+k]
        goal=q.logits(anchor)
        def nll(logits,labels):
            return F.cross_entropy(logits.flatten(0,1),labels.flatten(),reduction='none').view(len(rows),k)
        cond=m.emit(real[:,i],k)
        tf=q.logits(m.translate(cond,k,mode))
        dec=q.logits(end)
        result.append(dict(ids=pred.argmax(-1),rows=q.logits(m.read(z,mode)).argmax(-1),
            top=z[2].argmax(-1),mass=z[2].amax(-1),confidence=pred.softmax(-1).amax(-1),
            obsKL=kl(pred,probs),nextKL=kl(dec,goal),next=dec.argmax(-1)==goal.argmax(-1),
            cos=F.cosine_similarity(end,anchor),baseCos=F.cosine_similarity(t[:,i],anchor),
            nativeNLL=nll(q.logits(real[:,i:i+k]),orig[:,i:i+k]),
            realNLL=nll(tf,orig[:,i:i+k]),ref=y[:,i:i+k]))
    return {key:torch.stack([v[key] for v in result],1).cpu().numpy() for key in result[0]}

@torch.no_grad()
def pairtest(q,m,rows,k):
    # Fixed pairing in corpus order within language, no pair tuning.
    t,y=teacher(q,rows,4)
    grouped={};pairs=[]
    for i,r in enumerate(rows):
        key=(r['lang'],int(y[i,0]))
        pool=grouped.setdefault(key,[])
        j=next((j for j in pool if not torch.equal(y[i,1:k],y[j,1:k])),None)
        if j is None:pool.append(i)
        else:pairs.append([j,i]);pool.remove(j)
    assert len(pairs)>0
    vals=[]
    for ix in range(0,len(pairs),8):
        idx=torch.tensor(pairs[ix:ix+8]).flatten()
        h,_,cache=q.start([rows[i] for i in idx.tolist()])
        z=m.emit(h,k)
        order=torch.arange(len(idx))^1
        other=tuple(torch.cat([u[:,:1],u[order,1:]],1) for u in z)
        row=[idx]
        for trial,mode in [(z,'normal'),(other,'normal'),(z,'first')]:
            s=q.logits(m.translate(trial,k,mode))[:,1:]
            def nll(labels):
                return -s.log_softmax(2).gather(2,labels[:,:,None]).squeeze(-1).mean(1)
            actual=nll(y[idx,1:k]);counter=nll(y[idx[order],1:k])
            end,_=q.advance(m.feedback(q,trial,mode),cache,k)
            row.extend([actual,counter,kl(q.logits(end),q.logits(t[idx,k]))])
        vals.append(torch.stack([r.cpu() for r in row],1))
    return torch.cat(vals).numpy()

if __name__=='__main__':
    torch.set_num_threads(2);out.mkdir(exist_ok=True)
    d=json.load(open('data.json'));train=d['train'];test=d['test'];q=fetch()
    print('weights',sum(p.numel() for p in Future().parameters()))
    for k in (2,4):smoke(q,train[:8],k)
    tic=time.time()
    trainref=torch.cat([teacher(q,train[j:j+32],12)[0] for j in range(0,len(train),32)])
    print('teacher',round(time.time()-tic,2))
    for seed in (8501,8502):fit(q,train,trainref,seed)
    for k in (2,4):
        for seed in (8501,8502):
            for label in ['warm','normal','first','flat','noP']:
 
                model=Future().cuda().eval()
                pre='warm' if label=='warm' else 'final'
                model.load_state_dict(torch.load(out/f'{pre}{seed}k{k}.pt',weights_only=True))
                tic=time.time()
                packs=[evaluate(q,model,test[j:j+16],k,label) for j in range(0,len(test),16)]
                v={key:__import__('numpy').concatenate([p[key] for p in packs]) for key in packs[0]}
                if label=='normal':v['pairs']=pairtest(q,model,test,k)
                __import__('numpy').savez_compressed(out/f'{label}{seed}k{k}.npz',**v)
                print('eval',k,seed,label,len(v['ids']),round(time.time()-tic,2))
    print('peak',torch.cuda.max_memory_allocated())
