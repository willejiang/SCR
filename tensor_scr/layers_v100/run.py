from go import *
ARMS='ABCDES'
SEEDS=[9101,9102]
class Layers(Grain):
    def __init__(self,k):
        super().__init__('D1')
        self.arm=k
        if k in 'ES':self.alpha=nn.Parameter(torch.zeros(2 if k=='S' else 1,24))
        self.mode='normal'
    def mixture(self,h):
        if self.arm in 'ABCD':return h[:,8*'ABCD'.index(self.arm)].float(),None
        weights=self.alpha.softmax(-1)
        if self.mode=='swap':weights=weights.flip(0)
        if self.mode=='mean':weights=weights.mean(0,keepdim=True)
        if self.mode=='uniform':weights=torch.full_like(weights,1/24)
        y=(weights@h[:,1:].flatten(2).float()).reshape(len(h),-1,M,D)
        return y[:,0],y[:,1] if y.shape[1]==2 else None
    def encode(self,h,c,v,override=None):
        hr,hp=self.mixture(h)
        if hp is None:return super().encode(hr,c,v,override)
        def trunk(x):return self.enc(self.ctx(x)+c+self.position,src_key_padding_mask=~v)
        tr,tp=trunk(hr),trunk(hp);t=(tr+tp)/2
        score=self.route(torch.cat([t,nxt(t)],-1).detach()).squeeze(-1)
        allowed=v&nxt(v);allowed[:,-1]=False
        logit=score.masked_fill(~allowed,-1e4)
        hard=(logit>0)&(logit>=prev(logit))&(logit>nxt(logit))
        m=(hard if override is None else override).float()
        if self.training:
            prob=logit.sigmoid();m=m+(prob-prob.detach())
        s=tail(m)
        z=self.pack(torch.cat([c,s*nxt(c)],-1))*tail(v.float()-prev(m))
        z=F.pad(torch.cat([z[:,:,:128],s*z[:,:,128:256]],-1),(0,96))
        def header(u):return self.rel(torch.cat([u,s*nxt(u)+prev(s)*prev(u)],-1))*tail(v.float())
        rp=torch.cat([header(tr)[:,:,:32],header(tp)[:,:,32:]],-1)
        return (z,rp[:,:,:64],rp[:,:,64:],m,v),score,allowed
@torch.no_grad()
def cache(q,rows):
    H=torch.empty(len(rows),25,M,D,device='cuda',dtype=torch.float16)
    meta=[]
    for j in range(0,len(rows),24):
        b=rows[j:j+24];l=max(len(a['ids']) for a in b)
        pool=torch.zeros(len(b),M,l)
        for i,a in enumerate(b):
            for k,sp in enumerate(a['spans']):pool[i,k,[t+l-len(a['ids']) for t in sp]]=1/len(sp)
        pool=pool.cuda()
        def save(n,x):H[j:j+len(b),n]=F.layer_norm(x,(D,)).half()
        def hook(n,x,norm):
            if n<24:save(n,pool@x.float())
            return x
        _,(h,e,v),_=q.start(b,hook);save(0,e[:,:M]);save(24,h[:,:M])
        assert torch.equal(pool.sum(-1)>0,v[:,:M])
        def tag(key):return torch.tensor([a[key]+[0]*(M-len(a[key])) for a in b],device='cuda')
        meta.append([v[:,:M],tag('r'),tag('h'),tag('R')[:,:2],tag('P')[:,:2]])
    assert torch.isfinite(H.flatten(1).amax(1)).all()
    return attach(q,(H,*(torch.cat(t) for t in zip(*meta))),rows,9101)
def fit(k,seed,data,smoke):
    torch.manual_seed(seed);m=Layers(k).cuda()
    params=[p for n,p in m.named_parameters() if n!='alpha']
    groups=[dict(params=params)]
    if k in 'ES':groups.append(dict(params=[m.alpha],lr=.02,weight_decay=0.))
    opt=torch.optim.AdamW(groups,lr=.0015)
    name=k+str(seed);path=out/(name+'.pt');tic=time.time()
    gen=torch.Generator(device='cuda').manual_seed(seed);start=0
    if not smoke and path.exists():
        z=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(z['model']);opt.load_state_dict(z['opt']);gen.set_state(z['gen'])
        torch.set_rng_state(z['cpu']);torch.cuda.set_rng_state(z['gpu']);start=z['i']
    for i in range(start,480 if smoke else 1200):
        ids=torch.arange(8,device='cuda') if smoke else torch.randint(len(data[0]),(40,),generator=gen,device='cuda')
        opt.zero_grad(set_to_none=True)
        loss,hit,rec=m.step(*(a[ids] for a in data));loss.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1,error_if_nonfinite=True)
        if i==0:
            assert norm>0 and m.ctx.weight.grad.norm()>0 and m.rel[1].weight.grad.norm()>0 and m.pack.weight.grad.norm()>0
            if k in 'ES':assert (m.alpha.grad.norm(dim=1)>0).all()
        opt.step()
        if smoke and (i+1)%40==0:
            print('gate',name,i+1,int(hit.sum()),float(rec.detach()))
            if hit.all() and rec<.12:return
        if not smoke and (i+1)%400==0:
            torch.save(dict(model=m.state_dict(),opt=opt.state_dict(),i=i+1,gen=gen.get_state(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),path.with_suffix('.tmp'))
            os.replace(path.with_suffix('.tmp'),path)
            print('fit',name,i+1,float(loss.detach()),round(time.time()-tic,2))
    if smoke:raise RuntimeError('gate '+name)
    return m.eval()
@torch.no_grad()
def decoder(q):
    codec=load_d(9101,'cuda');reader=Reader('C')
    reader.load_state_dict(torch.load('C9101.pt',map_location='cpu',weights_only=True)['reader'])
    reader.cuda().eval().requires_grad_(False)
    tab=codec.reduce(F.normalize(q.e.float(),dim=1)*math.sqrt(D))
    layer=codec.c[1]
    basis=torch.linalg.qr(torch.stack([torch.ones(32,device='cuda'),codec.combine.bias],1)).Q
    def proj(a):return a-(a@basis)@basis.T
    one=F.normalize(layer(codec.combine(F.pad(tab[:,None,:],(0,64,0,3))).flatten(1)),dim=1)
    many=F.normalize(proj(tab@codec.combine.weight[:,:32].T),dim=1)
    old=F.normalize(q.e[:,:128].float(),dim=1).half()
    def top(x,t):
        if not len(x):return torch.empty(0,device=x.device,dtype=torch.long)
        return torch.cat([(b@t.T).argmax(1) for b in F.normalize(x,dim=1).split(128)])
    def read(x):
        y=torch.full((len(x),12),-1,device=x.device,dtype=torch.long)
        lens=reader.length(x).argmax(1)+1
        y[lens==1,0]=top(x[lens==1],one)
        blocks=((x-layer.bias)/layer.weight).reshape(-1,4,32)
        mask=((lens>1)&(lens<=4))[:,None]&(torch.arange(4,device=x.device)[None,:]<lens[:,None])
        y[:,:4][mask]=top(proj(blocks[mask]),many)
        if (lens>4).any():y[lens>4]=infer(reader,x[lens>4],old,None)
        return y
    return read
@torch.no_grad()
def evaluate100(m,b,read):
    H,c,v=b[:3];res={}
    for mode in ['normal']+(['swap','mean','uniform'] if m.arm=='S' else ['uniform'] if m.arm=='E' else []):
        m.mode=mode
        u=m.encode(H,c,v)[0]
        a,p,x=m.decode(*u)
        res[mode]=torch.stack([a.argmax(-1),p.argmax(-1)],-1)
        if mode=='normal':
            y=torch.full((*v.shape,12),-1,device=v.device,dtype=torch.long);y[v]=read(x[v])
            res['lex']=y;res['merge']=u[3]
    return {k:a.cpu().numpy() for k,a in res.items()}
if __name__=='__main__':
    out.mkdir(exist_ok=True);torch.set_num_threads(2)
    raw=json.load(open('data.json'));q=fetch()
    tiny=cache(q,raw['train'][:8])
    for seed in SEEDS:
        for k in ARMS:fit(k,seed,tiny,True)
    print('all gates passed')
    tr=cache(q,raw['train']);te=cache(q,raw['test']);read=decoder(q)
    for seed in SEEDS:
        for k in ARMS:
            m=fit(k,seed,tr,False)
            batches=[evaluate100(m,[a[j:j+40] for a in te],read) for j in range(0,len(te[0]),40)]
            np.savez_compressed(out/(k+str(seed)+'.npz'),**{n:np.concatenate([b[n] for b in batches]) for n in batches[0]})
    print('peak',torch.cuda.max_memory_allocated())
