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

def run(q,rows,t,y,arm,seed,smoke,port=None):
    torch.manual_seed(seed)
    reading=arm=='reader'
    name=f'{arm}{seed}'
    m=(Port() if reading else Think(arm,port)).cuda()
    opt=torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.01)
    path=out/(name+'.pt')
    start=0
    if path.exists() and not smoke:
        v=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(v['model']);opt.load_state_dict(v['opt']);start=v['step']
        torch.set_rng_state(v['cpu']);torch.cuda.set_rng_state(v['gpu'])
    g=torch.Generator().manual_seed(seed)
    total=180 if smoke else (180 if reading else 120)
    batches=torch.randint(len(rows),(total,8 if reading else 6),generator=g)
    tic=time.time()
    for i in range(start,total):
        idx=list(range(8)) if smoke else batches[i].tolist()
        b=[rows[j] for j in idx]
        target=t[idx]
        ids=y[idx]
        opt.zero_grad(set_to_none=True)
        x,cache=q.prepare(b)
        if reading:
            u=m.diagnose(q,x,cache,ids[:,0],'oracle')[:,1:]
            s=q.logits(u)
            loss=kl(s,q.logits(target[:,:2])).mean()+.25*(1-cos(u,target[:,:2])).mean()
            if smoke:loss=.1*loss+F.cross_entropy(s.flatten(0,1),ids[:,:2].flatten())
            hit=(s.argmax(-1)==ids[:,:2]).all(1)
        else:
            n=3 if not smoke or i==0 else 1
            seq=m.roll(q,x,cache,n)
            loss=0
            for j,(scores,z,p,u,d) in enumerate(seq):
                v=target[:,4*j:4*j+4]
                cur=kl(scores,q.logits(v)).mean()+.25*(1-cos(u,v)).mean()
                block=ids[:,4*j:4*j+4]
                if arm=='A':
                    goal=F.normalize(q.e[block].float(),dim=-1).mean(1)
                    sim=F.normalize(d,dim=-1)@F.normalize(goal,dim=-1).T
                    cur=cur+.25*(1-cos(d,goal)).mean()+.1*F.cross_entropy(sim/.12,torch.arange(len(d),device=d.device))
                if arm in 'BC':
                    # ordered, contextual outputs of the frozen teacher
                    sim=F.normalize(d.flatten(1),dim=-1)@F.normalize(v.flatten(1),dim=-1).T
                    cur=cur+.25*(1-cos(d,v)).mean()+.1*F.cross_entropy(sim/.12,torch.arange(len(d),device=d.device))
                if smoke and i>0:cur=.1*cur+F.cross_entropy(scores.flatten(0,1),ids[:,:4].flatten())
                loss=loss+cur/n
            hit=(seq[0][0].argmax(-1)==ids[:,:4]).all(1)
        loss.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        if i==0:
            if reading:assert m.write[-1].weight.grad.norm()>0
            if arm in ('B','C'):assert m.up[-1].weight.grad.norm()>0
            check=m.read[-1].weight if reading else m.queries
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
    for key,v in [('cos',z),('res',u)]:
        h=F.normalize(v,dim=-1)
        a[key]=(h@h.transpose(-1,-2))[:,:,torch.triu(torch.ones(4,4,dtype=torch.bool,device=h.device),1)]
    for edit in ['repeat']+['cut','offplan','swap']+(['flip'] if m.arm!='A' else []):
        v=torch.stack([b[0] for b in m.roll(q,x,c,3,edit)],1)
        a[edit]=v.argmax(-1)
        a[edit+'kl']=kl(v,q.logits(t[:,:12]).reshape_as(v))
    if m.arm=='A':
        goal=F.normalize(q.e[y[:,:4]].float(),dim=-1).mean(1)
        a['retrieval']=F.normalize(d[:,0],dim=-1)@F.normalize(goal,dim=-1).T
    else:
        a['retrieval']=F.normalize(d[:,0].flatten(1),dim=-1)@F.normalize(t[:,:4].flatten(1),dim=-1).T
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
    scores=[ref]+[q.logits(m.emit(q,x,c,e)[0][:,1]) for e in ('normal','fact','para','offplan')]
    return torch.stack([s.gather(1,opts[:,:,1]) for s in scores],1).cpu()

@torch.no_grad()
def checkport(q,m,rows,t,y):
    x,c=q.prepare(rows)
    a={}
    for edit in ('oracle','off','raw','pred','wrong'):
        u=m.diagnose(q,x,c,y[:,0],edit)
        for n,h,j in [('direct',u[:,0],0),('learned',u[:,1],0),(edit,u[:,2],1)]:
            s=q.logits(h)
            a[n]=torch.stack([kl(s,q.logits(t[:,j])),(s.argmax(-1)==y[:,j]).float()],1).cpu()
    return a
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    torch.set_num_threads(2)
    q=fetch();data=json.load(open('data.json'));train=data['train'];test=data['test']
    pairs=json.load(open('pairs.json'))
    sm=teacher(q,train[:8],12)
    seeds=[8901,8902]
    for s in seeds:run(q,train[:8],*sm,'reader',s,True)
    def reference(rows):
        return tuple(torch.cat(z) for z in zip(*(teacher(q,rows[i:i+24],12) for i in range(0,len(rows),24))))
    tr=reference(train);te=reference(test)
    ports={}
    for s in seeds:
        port=run(q,train,*tr,'reader',s,False).requires_grad_(False)
        ports[s]=port
        d=[checkport(q,port,test[i:i+12],te[0][i:i+12],te[1][i:i+12]) for i in range(0,len(test),12)]
        np.savez_compressed(out/f'reader{s}.npz',**{k:torch.cat([v[k] for v in d]).numpy() for k in d[0]})
        print('port evaluated',s)
    for s in seeds:
        for arm in 'ABCDE':run(q,train[:8],*sm,arm,s,True,ports[s])
    print('all gates passed')
    for s in seeds:
        for arm in 'ABCDE':
            model=run(q,train,*tr,arm,s,False,ports[s])
            name=arm+str(s)
            data=[assess(q,model,test[i:i+12],te[0][i:i+12],te[1][i:i+12]) for i in range(0,len(test),12)]
            results={k:torch.cat([v[k] for v in data]).numpy() for k in data[0]}
            results['semantic']=torch.cat([sem(q,model,pairs[i:i+12]) for i in range(0,48,12)]).numpy()
            np.savez_compressed(out/(name+'.npz'),**results)
            print('eval',name,time.time())
    print('peak',torch.cuda.max_memory_allocated())
