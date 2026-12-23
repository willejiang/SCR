from net import *
import numpy as np
N=12
def tokens(items,dev):
    return torch.tensor([a['ids']+[-1]*(N-len(a['ids'])) for a in items],device=dev)
def load_d(seed,dev):
    b=Codec('D1')
    ck=torch.load('D1'+str(seed)+'.pt',map_location='cpu',weights_only=True)
    assert ck['i']==800
    b.load_state_dict(ck['model'])
    return b.eval().requires_grad_(False).to(dev)
@torch.no_grad()
def content(m,q,y):
    # original D1.content implementation, compact lookup for this chunk only
    unique,iv=y.unique(return_inverse=True)
    m.ids=iv.reshape_as(y)+1
    m.ids[y<0]=0
    m.emb=F.pad(F.normalize(q.e[unique.clamp_min(0)].float(),dim=1)*math.sqrt(D),(0,0,1,0))
    return m.content(torch.arange(len(y),device=y.device)[None])[0]
@torch.no_grad()
def graph(m,q,rows):
    items=[dict(ids=[a['ids'][p] for p in sp]) for a in rows for sp in a['spans']]
    data=[]
    for start in range(0,len(rows),32):
        b=rows[start:start+32]
        _,(h,_,v),_=q.start(b)
        h=F.layer_norm(h[:,:L],(D,));v=v[:,:L]
        flat=[dict(ids=[a['ids'][p] for p in sp]) for a in b for sp in a['spans']]
        y=tokens(flat,h.device)
        c=content(m,q,y)
        m.ids=F.pad(m.ids,(0,0,1,0))
        w=torch.zeros_like(v,dtype=torch.long);w[v]=torch.arange(1,len(y)+1,device=y.device)
        z=torch.zeros_like(w)
        cc,r,p=m.encode(h,w,v,z)
        assert torch.allclose(cc[v],c,atol=2e-5)
        def read(rr,pp):
            a,head=m.decode(cc,rr,pp,v)
            return torch.stack([a.argmax(-1),head.argmax(-1)],-1)
        order=torch.arange(L,device=h.device).repeat(len(b),1)
        for i,a in enumerate(b):
            x,t=a['focus'][1:3] if a['tag']=='coord' else a['focus'][:2]
            order[i,x]=t;order[i,t]=x
        j=torch.arange(len(b),device=h.device)[:,None]
        data.append(dict(out=read(r,p),swapR=read(r[j,order],p),swapP=read(r,p[j,order]),role=m.semantic(r[:,:,16:48]).argmax(-1),ptr=p.argmax(-1)))
    return items,{k:torch.cat([x[k] for x in data]).cpu().numpy() for k in data[0]}

class Reader(nn.Module):
    def __init__(self,arm):
        super().__init__();self.arm=arm
        self.length=nn.Sequential(nn.Linear(128,192),nn.GELU(),nn.Linear(192,N))
        if arm=='A':self.lin=nn.Linear(128,N*128);return
        self.pos=nn.Parameter(torch.randn(N,128)*.2)
        self.proj=nn.Linear(32,128)
        self.ff=nn.Sequential(nn.LayerNorm(128),nn.Linear(128,256),nn.GELU(),nn.Linear(256,128))
        if arm in 'BE':
            self.map=nn.Parameter(torch.randn(N,128,128)/math.sqrt(128))
            if arm=='E':self.up=nn.Linear(128,D)
        if arm in 'CD':
            self.addr=nn.Parameter(torch.randn(4,128)*.25)
            self.cross=nn.MultiheadAttention(128,4,batch_first=True,dropout=0.)
        if arm=='D':
            self.layer=nn.TransformerEncoderLayer(128,4,256,0.,batch_first=True,norm_first=True)
    def forward(self,c,prev=None):
        if self.arm=='A':return self.lin(c).view(-1,N,128)
        mem=self.proj(c.reshape(-1,4,32))
        if self.arm in 'BE':
            x=torch.einsum('bi,pij->bpj',c,self.map)+self.pos+mem.repeat(1,3,1)
        else:
            x=self.pos.expand(len(c),-1,-1)
            if self.arm=='D':
                x=x+prev
                x=self.layer(x,src_mask=torch.ones(N,N,device=c.device,dtype=torch.bool).triu(1))
            x=x+self.cross(x,mem+self.addr,mem,need_weights=False)[0]
        x=x+self.ff(x)
        return self.up(x) if self.arm=='E' else x
def shift(y,table):
    return F.pad(table[y[:,:-1].clamp_min(0)]*6,(0,0,1,0))
def loss(m,c,y,table,small,neg):
    mask=y>=0
    x=m(c,shift(y,small) if m.arm=='D' else None)[mask]
    ids,ix=torch.cat([y[mask],neg]).unique(return_inverse=True)
    u=F.normalize(x,dim=-1)
    return (F.cross_entropy(28*(u@table[ids].T),ix[:len(x)])+
            (1-(u*F.normalize(table[y[mask]],dim=1)).sum(-1)).mean()+
            .5*F.cross_entropy(m.length(c),mask.sum(-1)-1))
@torch.no_grad()
def infer(m,c,table,small):
    length=m.length(c).argmax(1)+1
    def top(x):
        q=F.normalize(x,dim=-1).half()
        return torch.cat([(a@table.T).argmax(-1) for a in q.split(256)])
    if m.arm=='D':
        y=torch.zeros(len(c),N,dtype=torch.long,device=c.device)
        for j in range(N):y[:,j]=top(m(c,shift(y,small))[:,j])
    else:y=top(m(c).flatten(0,1)).view(-1,N)
    return y.masked_fill(torch.arange(N,device=c.device)[None]>=length[:,None],-1)
def train(k,seed,c,y,banks,gate):
    torch.manual_seed(seed);dev=c.device
    m=Reader(k).to(dev)
    table=banks[int(k=='E')];small=banks[0]
    opt=torch.optim.AdamW(m.parameters(),lr=.002)
    gen=torch.Generator(device=dev).manual_seed(seed)
    name=k+str(seed);path=out/(name+'.pt');begin=0
    if not gate and path.exists():
        ck=torch.load(path,map_location='cpu',weights_only=True)
        begin=ck['i'];m.load_state_dict(ck['reader']);opt.load_state_dict(ck['opt']);gen.set_state(ck['gen'])
        torch.set_rng_state(ck['cpu']);torch.cuda.set_rng_state(ck['gpu'])
    start=time.time()
    for i in range(begin,400 if gate else 1600):
        if gate:a,b=c,y
        else:
            idx=torch.randint(len(c),(96,),generator=gen,device=dev)
            a,b=c[idx],y[idx]
        neg=torch.randint(len(table),(512,),generator=gen,device=dev)
        opt.zero_grad(set_to_none=True)
        l=loss(m,a,b,table,small,neg)
        l.backward()
        grad=torch.nn.utils.clip_grad_norm_(m.parameters(),1,error_if_nonfinite=True)
        if i==0:assert grad>0 and all(p.grad is not None for n,p in m.named_parameters())
        opt.step()
        if gate and (i+1)%40==0:
            pred=infer(m,c,table.half(),small)
            hits=(pred==y).all(1).sum().item()
            print('gate',name,i+1,hits,float(l.detach()))
            if hits==8:return
        if not gate and (i+1)%400==0:
            torch.save(dict(reader=m.state_dict(),opt=opt.state_dict(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state(),gen=gen.get_state(),i=i+1),path.with_suffix('.tmp'))
            os.replace(path.with_suffix('.tmp'),path)
            print('fit',name,i+1,round(float(l.detach()),4),round(time.time()-start,2))
    if gate:raise RuntimeError('gate '+name)
    return m.eval()
def vocab(q):
    e=q.e.float()
    return F.normalize(e[:,:128],dim=1).contiguous(),e/e.norm(dim=1).mean()
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    torch.set_num_threads(2);raw=json.load(open('data.json'));q=fetch()
    banks=vocab(q);print('vocab',len(q.e))
    seeds=[9101,9102]
    tr=raw['train'];smoke=[next(a for a in tr[j:] if a['kind']==kind and lo<=len(a['ids'])<=hi) for kind,lo,hi,j in [('coord',1,12,0),('coord',1,12,len(tr)-1000),('word',1,1,0),('word',2,3,1),('phrase_en',2,3,0),('phrase_zh',2,4,0),('word',1,1,100),('word',1,1,500)]]
    assert len(set(a['text'] for a in smoke))==8
    for seed in seeds:
        b=load_d(seed,'cuda');y=tokens(smoke,'cuda')
        for k in 'ABCDE':train(k,seed,content(b,q,y),y,banks,True)
    print('all gates passed')
    for seed in seeds:
        b=load_d(seed,'cuda')
        items,results=graph(b,q,raw['graph'])
        np.savez_compressed(out/f'graph{seed}.npz',**results)
        y=tokens(tr,'cuda');c=torch.cat([content(b,q,t) for t in y.split(512)])
        test=tokens(raw['test']+items,'cuda');z=torch.cat([content(b,q,t) for t in test.split(512)])
        for k in 'ABCDE':
            m=train(k,seed,c,y,banks,False)
            table=banks[int(k=='E')].half()
            ans=torch.cat([infer(m,t,table,banks[0]) for t in z.split(256)])
            np.savez_compressed(out/f'{k}{seed}.npz',pred=ans.cpu().numpy())
            print('eval',k,seed)
    print('peak',torch.cuda.max_memory_allocated())

