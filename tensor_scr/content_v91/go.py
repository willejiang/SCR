from net import *
import numpy as np
@torch.no_grad()
def prepare(q,tr,te):
    global vocab,bank
    vocab={}
    for a in tr+te:
        a['index']=[]
        for word,span in zip(a['w'],a['spans']):
            key=tuple(a['ids'][j] for j in span)
            if key not in vocab:vocab[key]=word
    lut={k:i for i,k in enumerate(vocab)}
    for a in tr+te:
        a['index']=[lut[tuple(a['ids'][j] for j in span)] for span in a['spans']]
    uniq=sorted({j for k in vocab for j in k});num={t:i+1 for i,t in enumerate(uniq)}
    dev=q.e.device
    ids=torch.tensor([[num[t] for t in k]+[0]*(12-len(k)) for k in vocab],device=dev)
    raw=F.pad(q.e[uniq].float(),(0,0,1,0))
    mean=F.normalize(raw[ids].sum(1),dim=1)*math.sqrt(D)
    emb=F.normalize(raw,dim=1)*math.sqrt(D)
    targets=F.normalize(F.normalize(emb[:,:128],dim=1)[ids].flatten(1),dim=1)
    bank=dict(ids=ids,mean=mean,emb=emb,targets=targets)
def model(k,dev):
    m=Codec(k).to(dev)
    for a,b in bank.items():setattr(m,a,b)
    return m
def cache(q,rows):
    data=[]
    for j in range(0,len(rows),24):
        b=rows[j:j+24]
        _,(h,w,v),_=q.start(b)
        def tag(key):return torch.tensor([a[key]+[0]*(L-len(a[key])) for a in b],device=h.device)
        data.append((F.layer_norm(h[:,:L],(D,)),tag('index'),v[:,:L],tag('z'),tag('y'),tag('r'),tag('h')))
    return tuple(torch.cat(a) for a in zip(*data))

def train(data,k,seed,smoke):
    torch.manual_seed(seed)
    m=model(k,'cuda')
    opt=torch.optim.AdamW(m.parameters(),lr=.001)
    name=k+str(seed)
    path=out/(name+'.pt');start=0
    if not smoke and path.exists():
        a=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(a['model']);opt.load_state_dict(a['opt'])
        torch.set_rng_state(a['cpu']);torch.cuda.set_rng_state(a['gpu']);start=a['i']
    g=torch.Generator().manual_seed(seed)
    n=len(data[0])
    batches=[torch.arange(8)]*180 if smoke else [x for epoch in range(10) for x in torch.randperm(n,generator=g).split(40)]
    tic=time.time()
    for i in range(start,len(batches)):
        ix=batches[i].cuda()
        opt.zero_grad(set_to_none=True)
        loss,hit,lex=m.loss(*(v[ix] for v in data))
        loss.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1,error_if_nonfinite=True)
        if i==0:
            for layer in [m.order,m.r[1],m.pointer,m.read[-1]]+([m.group] if True else []):
                assert layer.weight.grad.norm()>0
            print('grad',name,float(norm))
        opt.step()
        if smoke and (i+1)%10==0:
            print('smoke',name,i+1,int(hit.sum()),round(float(lex.detach()),4))
            if hit.all() and lex<.15:return
        if not smoke and (i+1)%160==0:
            torch.save(dict(model=m.state_dict(),opt=opt.state_dict(),i=i+1,cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),path.with_suffix('.tmp'))
            os.replace(path.with_suffix('.tmp'),path)
            print('fit',name,i+1,round(float(loss.detach()),4),round(time.time()-tic,2))
    if smoke:raise RuntimeError('gate')
    return m.eval()

@torch.no_grad()
def assess(m,b,items,bank):
    h,w,v,z,sy,ro,head=b
    c,r,p=m.encode(h,w,v,z)
    n=len(h);dev=h.device
    def predict(c,r,p):
        a,b=m.decode(c,r,p,v)
        return torch.stack([a.argmax(-1),b.argmax(-1)],-1)
    normal=predict(c,r,p)
    d={'out':normal,'ptr':p.argmax(-1),'mass':p.amax(-1),'syn':m.syntax(r[:,:,:16]).argmax(-1),'sem':m.semantic(r[:,:,16:48]).argmax(-1)}
    # Frozen embedding dictionary; include all types and leading-space variants.
    d['lex']=(F.normalize(m.order(c),dim=2)@m.targets.T).argmax(-1)
    d['old']=(F.normalize(m.lex(c),dim=2)@m.mean.T).argmax(-1)
    d['idx']=w
    d['noR']=predict(c,r*0,p)
    d['noC']=predict(c*0,r,p)
    d['noP']=predict(c,r,torch.ones_like(p)/L)
    d['freeOnly']=predict(c,torch.cat([r[:,:,:48]*0,r[:,:,48:]],-1),p)
    d['noFree']=predict(c,torch.cat([r[:,:,:48],r[:,:,48:]*0],-1),p)
    d['local']=predict(c,r,p*(z[:,:,None]==z[:,None,:]))
    idx=torch.arange(L,device=dev).expand(n,-1).clone()
    for i,x in enumerate(items):
        if x['tag'] in ['voice','extra','attr','coord']:
            t=x['focus']
            a,b=t[1:3] if x['tag']=='coord' else t[:2]
            idx[i,a]=b;idx[i,b]=a
    j=torch.arange(n,device=dev)[:,None]
    other=r[j,idx]
    d['swapR']=predict(c,other,p)
    d['swapSem']=predict(c,torch.cat([r[:,:,:16],other[:,:,16:48],r[:,:,48:]],-1),p)
    d['swapP']=predict(c,r,p[j,idx])
    d['swapC']=predict(c[j,idx],r,p)
    newp=p.clone()
    for i,x in enumerate(items):
        if x['tag']=='attr':
            a,b,s,t=x['focus']
            newp[i,a]=0;newp[i,b]=0;newp[i,a,t]=1;newp[i,b,s]=1
    d['forceP']=predict(c,r,newp)
    # Shuffle bottleneck rows together with pointer columns, restore predicted addresses.
    perm=(v.sum(1,keepdim=True)-1-torch.arange(L,device=dev))%L
    perm=torch.where(v,perm,torch.arange(L,device=dev))
    res=predict(c[j,perm],r[j,perm],p[j,perm].gather(2,perm[:,None].expand(-1,L,-1)))[j,perm]
    res[:,:,1]=perm.gather(1,res[:,:,1])
    d['permuted']=res
    return {k:y.cpu().numpy() for k,y in d.items()}

def smoke_ids(rows):
    return [next(i for i,a in enumerate(rows) if a['tag']==tag and (tag!='ud' or a['lang']==sub) and (tag!='coord' or a['fmt']==sub) and (tag!='voice' or a['voice']==sub)) for tag,sub in [('ud','en'),('ud','zh'),('voice',0),('voice',1),('attr',0),('coord',0),('coord',2),('nest',0)]]

if __name__=='__main__':
    out.mkdir(exist_ok=True)
    raw=json.load(open('data.json'));tr=raw['train'];te=raw['test']
    q=fetch()
    torch.set_num_threads(2)
    prepare(q,tr,te)
    smoke=cache(q,[tr[i] for i in smoke_ids(tr)])
    for seed in (9101,9102):
        for k in [a+b for a in 'ABCD' for b in '01']:train(smoke,k,seed,True)
    print('all gates passed')
    tic=time.time()
    data=cache(q,tr);test=cache(q,te)
    json.dump(list(vocab.values()),open(out/'words.json','w'),ensure_ascii=False)
    print('cache',len(vocab),time.time()-tic)
    del q
    for seed in (9101,9102):
        for k in [a+b for a in 'ABCD' for b in '01']:
            m=train(data,k,seed,False)
            results=[assess(m,[a[i:i+32] for a in test],te[i:i+32],bank) for i in range(0,len(te),32)]
            np.savez_compressed(out/(k+str(seed)+'.npz'),**{a:np.concatenate([v[a] for v in results]) for a in results[0]})
            print('eval',k,seed)
    print('peak',torch.cuda.max_memory_allocated())
