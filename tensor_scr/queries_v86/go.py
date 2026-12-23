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

def run(q,rows,t,y,reader,arm,seed,smoke):
    torch.manual_seed(seed)
    reading=arm=='reader'
    name=f'{arm}{seed}'
    m=reader if reading else Think().cuda()
    opt=torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.01)
    path=out/(name+'.pt')
    start=0
    if path.exists() and not smoke:
        v=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(v['model']);opt.load_state_dict(v['opt']);start=v['step']
        torch.set_rng_state(v['cpu']);torch.cuda.set_rng_state(v['gpu'])
    g=torch.Generator().manual_seed(seed)
    total=180 if smoke else (160 if reading else 180)
    batches=torch.randint(len(rows),(total,8 if reading else 6),generator=g)
    tic=time.time()
    for i in range(start,total):
        idx=list(range(8)) if smoke else batches[i].tolist()
        b=[rows[j] for j in idx]
        target=t[idx]
        ids=y[idx]
        opt.zero_grad(set_to_none=True)
        if reading:
            h,_,cache=q.start(b)
            a,_=m.run(q,q.e[ids[:,:2]],cache)
            scores=torch.stack([q.logits(a[mode]) for mode in 'DE'],1)
            ref=q.logits(target[:,2:3]).expand_as(scores)
            loss=kl(scores,ref).mean()+.2*sum((1-cos(a[k],target[:,2])).mean() for k in 'DE')
            hit=(scores.argmax(-1)==ref.argmax(-1)).all(1)
            if smoke:loss=loss*.1+F.cross_entropy(scores.flatten(0,1),ref.argmax(-1).flatten())
        else:
            x,cache=q.prepare(b)
            n=3 if not smoke or i==0 else 1
            seq=m.roll(q,x,cache,reader,n,early=arm!='late')
            loss=0
            for j,(scores,z,p,u) in enumerate(seq):
                ref=q.logits(target[:,2*j:2*j+2])
                cur=kl(scores,ref).mean()+.25*(1-cos(u,target[:,2*j:2*j+2])).mean()
                if arm=='margin':cur=cur+.5*min(1.,(i+1)/50)*repel(z,ids[:,2*j:2*j+2])
                if smoke and i>0:cur=.1*cur+F.cross_entropy(scores.flatten(0,1),ids[:,:2].flatten())
                loss=loss+cur/n
            hit=(seq[0][0].argmax(2)==ids[:,:2]).all(1)
        loss.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        if i==0:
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

@torch.no_grad()
def assess(q,reader,rows,ref,y,m=None,mode='C',early=True,edit='none'):
    d={}
    if m is None:
        h,_,cache=q.start(rows)
        z=q.e[y[:,:2]]
        outputs,newcache=reader.run(q,z,cache)
        outputs['A']=q.block(z,cache,'A')[0].mean(1)
        for tag,value in [('zero',z*0),('flip',z.flip(1)),('swap',z.roll(1,0))]:
            alt,_=reader.run(q,value,cache)
            for key in 'CDE':outputs[tag+key]=alt[key]
        outputs['cutE']=reader.run(q,z,cache,True)[0]['E']
        goal=q.logits(ref[:,2])
        for key,v in outputs.items():
            sc=q.logits(v)
            d[key]=torch.stack([kl(sc,goal),(sc.argmax(1)==goal.argmax(1)).float(),cos(v,ref[:,2])],1)
    else:
        x,c=q.prepare(rows)
        seq=m.roll(q,x,c,reader,4,mode,early,edit)
        s,z,p,u=[torch.stack(fields,1) for fields in zip(*seq)]
        d.update(ids=s.argmax(-1),ptr=p,ref=y,kl=kl(s,q.logits(ref[:,:8]).reshape_as(s)),
                 sim=cos(z[:,:,0],z[:,:,1]),hidden=cos(u[:,:,0],u[:,:,1]))
        # Conditional evaluation on actual corpus, second token probability
        # from the first parallel block before any autonomous feedback.
        actual=torch.tensor([r['suffix'][:2] for r in rows],device=x.device)
        d['nll']=F.cross_entropy(s[:,0].reshape(-1,s.size(-1)),actual.flatten(),reduction='none').view(-1,2)
        if edit=='none' and mode=='C':
            start,_,cc=q.start(rows)
            orig,_=q.step(q.e[actual[:,0]][:,None],cc)
            d['native2']=F.cross_entropy(q.logits(orig),actual[:,1],reduction='none')
            # Use independent correct pairs only as a diagnostic for each block.
            cc0=cc
            pieces=[]
            for j in range(3):
                given=q.e[y[:,j*2:j*2+2]]
                a,_,_,cc0=m.emit(q,given,cc0,reader,mode,early)
                pieces.append(q.logits(a).argmax(1))
            d['forced']=torch.stack(pieces,1)
    return {k:v.cpu() for k,v in d.items()}
def evaluate(q,reader,rows,ref,y,name,*args):
    import numpy as np
    data=[assess(q,reader,rows[i:i+16],ref[i:i+16],y[i:i+16],*args) for i in range(0,len(rows),16)]
    np.savez_compressed(out/(name+'.npz'),**{k:torch.cat([v[k] for v in data]).numpy() for k in data[0]})
    print('eval',name)
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    torch.set_num_threads(2)
    q=fetch();data=json.load(open('data.json'));train=data['train'];test=data['test']
    sm=teacher(q,train[:8],8)
    seeds=[8601,8602]
    arms=['late','query','margin']
    for s in seeds:
        torch.manual_seed(s);run(q,train[:8],*sm,Reader().cuda(),'reader',s,True)
    tic=time.time()
    def reference(rows):
        return tuple(torch.cat(z) for z in zip(*(teacher(q,rows[i:i+24],8) for i in range(0,len(rows),24))))
    tr=reference(train);te=reference(test)
    print('reference',time.time()-tic)
    readers={}
    for s in seeds:
        torch.manual_seed(s)
        readers[s]=run(q,train,*tr,Reader().cuda(),'reader',s,False)
        readers[s].requires_grad_(False)
        evaluate(q,readers[s],test,*te,'reader'+str(s))
    for arm in arms:
        for s in seeds:run(q,train[:8],*sm,readers[s],arm,s,True)
    for arm in arms:
        for s in seeds:
            model=run(q,train,*tr,readers[s],arm,s,False)
            name=arm+str(s)
            evaluate(q,readers[s],test,*te,name,model,'C',arm!='late')
            if arm=='query':
                for mode in 'DE':evaluate(q,readers[s],test,*te,name+mode,model,mode)
                for edit in ['zeroq','repeat','reverse']:
                    evaluate(q,readers[s],test,*te,name+edit,model,'C',True,edit)
    print('peak',torch.cuda.max_memory_allocated())
