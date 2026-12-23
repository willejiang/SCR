from reader import *
M=30
def nxt(x):return x.roll(-1,1)
def prev(x):return x.roll(1,1)
def tail(x):return x.unsqueeze(-1)
def put(x,n):return F.pad(x,(0,n-x.size(-1)))
class Grain(nn.Module):
    def __init__(self,k):
        super().__init__();self.k=k
        self.ctx=nn.Linear(D,128);self.position=nn.Parameter(torch.randn(M,128)*.1)
        self.enc=nn.TransformerEncoder(nn.TransformerEncoderLayer(128,4,256,dropout=0.,batch_first=True,norm_first=True),2,enable_nested_tensor=False)
        self.route=nn.Sequential(nn.Linear(256,64),nn.GELU(),nn.Linear(64,1))
        self.pack=nn.Linear(256,352,bias=False)
        self.rel=nn.Sequential(nn.LayerNorm(256),nn.Linear(256,96))
        self.unpack=nn.Linear(352,256,bias=False)
        self.keys=nn.Linear(64,32);self.queries=nn.Linear(32,32)
        self.roles=nn.Sequential(nn.Linear(64,96),nn.GELU(),nn.Linear(96,16))
    def encode(self,h,c,v,override=None):
        t=self.enc(self.ctx(h)+c+self.position,src_key_padding_mask=~v)
        score=self.route(torch.cat([t,nxt(t)],-1).detach()).squeeze(-1)
        allowed=v&nxt(v);allowed[:,-1]=False
        logit=score.masked_fill(~allowed,-1e4)
        hard=(logit>0)&(logit>=prev(logit))&(logit>nxt(logit))
        if self.k=='A':hard=hard&False
        if override is not None:hard=override
        m=hard.float()
        if self.k=='D' and self.training:
            prob=logit.sigmoid()
            m=m+(prob-prob.detach())
        starts=tail(m);on=tail(v.float()-prev(m))
        # Only starts have nonzero payload. Second member has no independent R/P.
        def join(a):return torch.cat([a,starts*nxt(a)],-1)
        z=self.pack(join(c))*on
        z=torch.cat([z[:,:,:128],z[:,:,128:]*starts],-1)
        rp=self.rel(join(t))*on
        return (z,rp[:,:,:64],rp[:,:,64:],m,v),score,allowed
    def decode(self,z,r,p,m,v):
        s=tail(m);q=prev(s)
        def expand(x):
            a,b=x.chunk(2,-1)
            return a+prev(s*b)
        c=expand(self.unpack(z))
        a=expand(self.roles(r))
        key=expand(self.keys(r))
        query=expand(self.queries(p))
        ptr=(query@key.transpose(1,2))/4
        return a,ptr.masked_fill(~v[:,None,:],-1e4),c
    def step(self,h,c,v,r,p,b,d):
        u,score,allow=self.encode(h,c,v)
        a,ptr,x=self.decode(*u);m=u[3]
        mask=v&(r>0)
        base=F.cross_entropy(a[v],r[v])+F.cross_entropy(ptr[mask],p[mask])
        rec=(1-F.cosine_similarity(x,c,dim=-1))[v].mean()+.1*F.mse_loss(x[v],c[v])
        loss=base+2*rec
        if self.k in 'BC':
            loss=loss+.5*F.binary_cross_entropy_with_logits(score[allow],(b if self.k=='B' else d)[allow].float(),pos_weight=score.new_tensor(2.))
        if self.k=='D':
            loss=loss+10*((m.sum(1)/v.sum(1)-.18)**2).mean()
        exact=(((a.argmax(-1)==r)&((ptr.argmax(-1)==p)|~mask))|~v).all(1)
        return loss,exact,rec
@torch.no_grad()
def prepare(q,rows):
    data=[]
    for start in range(0,len(rows),24):
        batch=rows[start:start+24];_,(h,_,v),_=q.start(batch)
        def tag(k):return torch.tensor([a[k]+[0]*(M-len(a[k])) for a in batch],device=h.device)
        data.append((F.layer_norm(h[:,:M],(D,)),v[:,:M],tag('r'),tag('h'),tag('B'),tag('C')))
    return tuple(torch.cat(x) for x in zip(*data))
@torch.no_grad()
def attach(q,base,rows,seed):
    m=load_d(seed,'cuda')
    flat=[dict(ids=[a['ids'][j] for j in sp]) for a in rows for sp in a['spans']]
    ys=tokens(flat,'cuda')
    c=torch.zeros(len(rows),M,128,device='cuda')
    c[base[1]]=torch.cat([content(m,q,b) for b in ys.split(512)])
    return (base[0],c,*base[1:])
def train(k,seed,data,smoke=False):
    torch.manual_seed(seed);m=Grain(k).cuda()
    opt=torch.optim.AdamW(m.parameters(),lr=.0015)
    name=k+str(seed);path=out/(name+'.pt')
    gen=torch.Generator(device='cuda').manual_seed(seed);start=0
    if not smoke and path.exists():
        z=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(z['model']);opt.load_state_dict(z['opt']);gen.set_state(z['gen'])
        torch.set_rng_state(z['cpu']);torch.cuda.set_rng_state(z['gpu']);start=z['i']
    tic=time.time()
    for i in range(start,480 if smoke else 1600):
        ids=torch.arange(8,device='cuda') if smoke else torch.randint(len(data[0]),(40,),generator=gen,device='cuda')
        opt.zero_grad(set_to_none=True)
        loss,hit,rec=m.step(*(a[ids] for a in data))
        loss.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1,error_if_nonfinite=True)
        if i==0:
            assert norm>0 and m.pack.weight.grad.norm()>0 and m.rel[1].weight.grad.norm()>0
            if k!='A':assert m.route[0].weight.grad.norm()>0
        opt.step()
        if smoke and (i+1)%40==0:
            print('gate',name,i+1,int(hit.sum()),round(float(rec.detach()),5))
            if hit.all() and rec<.12:return
        if not smoke and (i+1)%400==0:
            torch.save(dict(model=m.state_dict(),opt=opt.state_dict(),i=i+1,gen=gen.get_state(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),path.with_suffix('.tmp'))
            os.replace(path.with_suffix('.tmp'),path)
            print('fit',name,i+1,float(loss.detach()),round(time.time()-tic,2))
    if smoke:raise RuntimeError('gate '+name)
    return m.eval()
@torch.no_grad()
def evaluate(m,data,rows,reader,table):
    h,c,v=data[:3]
    def read(u):
        a,head,x=m.decode(*u)
        return torch.stack([a.argmax(-1),head.argmax(-1)],-1),x
    u,_,_=m.encode(h,c,v)
    z,r,p,g,_=u
    norm,x=read(u)
    result={'out':norm,'merge':g}
    def lex(x):
        y=torch.full((*v.shape,12),-1,device=v.device,dtype=torch.long)
        y[v]=torch.cat([infer(reader,t,table,None) for t in x[v].split(256)])
        return y
    result['lex']=lex(x)
    result['noR']=read((z,r*0,p,g,v))[0]
    result['noP']=read((z,r,p*0,g,v))[0]
    result['split']=read(m.encode(h,c,v,torch.zeros_like(v))[0])[0]
    # Random legal segmentation with exactly the same row count per sentence
    rng=np.random.default_rng(9393)
    alt=torch.zeros_like(v)
    for i,(a,n) in enumerate(zip(rows,g.sum(1).int().tolist())):
        if n:
            choices=np.sort(rng.choice(len(a['w'])-n,n,replace=False))+np.arange(n)
            alt[i,choices.tolist()]=True
    tmp=m.encode(h,c,v,alt)[0]
    result['random']=read(tmp)[0]
    for op in ['R','P']:
        rr=r.clone();pp=p.clone()
        parent=(torch.arange(M,device=v.device)-prev(g).long()).tolist()
        for i,a in enumerate(rows):
            if op not in a['edits']:continue
            j,k=[parent[i][t] for t in a['edits'][op]]
            f=rr if op=='R' else pp
            f[i,[j,k]]=f[i,[k,j]]
        result[op]=read((z,rr,pp,g,v))[0]
    return {k:a.cpu().numpy() for k,a in result.items()}
if __name__=='__main__':
    out.mkdir(exist_ok=True);torch.set_num_threads(2)
    q=fetch();raw=json.load(open('data.json'));tr=raw['train'];te=raw['test']
    seeds=[9101,9102]
    for seed in seeds:
        b=attach(q,prepare(q,tr[:8]),tr[:8],seed)
        for k in 'ABCD':train(k,seed,b,True)
    print('all gates passed')
    base=prepare(q,tr);test=prepare(q,te)
    table=F.normalize(q.e[:,:128].float(),dim=1).half().contiguous()
    for seed in seeds:
        data=attach(q,base,tr,seed);ev=attach(q,test,te,seed)
        reader=Reader('C')
        reader.load_state_dict(torch.load('C'+str(seed)+'.pt',map_location='cpu',weights_only=True)['reader'])
        reader.cuda().eval().requires_grad_(False)
        for k in 'ABCD':
            m=train(k,seed,data);print('evaluate',k,seed)
            batches=[evaluate(m,[a[j:j+80] for a in ev],te[j:j+80],reader,table) for j in range(0,len(te),80)]
            np.savez_compressed(out/(k+str(seed)+'.npz'),**{n:np.concatenate([b[n] for b in batches]) for n in batches[0]})
    print('peak',torch.cuda.max_memory_allocated())
