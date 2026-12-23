from go import *
import copy
class Direct(Grain):
    def __init__(self):
        super().__init__('D1')
        self.a=nn.Linear(128,8)
        self.b=nn.Linear(128,64)
    def forward(self,h,c,v):
        t=self.enc(self.ctx(h)+c+self.position,src_key_padding_mask=~v)
        q,k=self.b(t).chunk(2,-1)
        return self.a(t),(q@k.transpose(1,2)/4).masked_fill(~v[:,None,:],-1e4)

def adapter():
    z=nn.Sequential(nn.Linear(D,8,bias=False),nn.Linear(8,128,bias=False))
    nn.init.zeros_(z[1].weight)
    return z

@torch.no_grad()
def cache(q,rows):
    allx=[]
    for start in range(0,len(rows),24):
        b=rows[start:start+24];t={}
        def hook(i,x,norm):
            if i in (8,16,23):t[i]=x
            return x
        _,(h,_,v),_=q.start(b,hook)
        pool=h.new_zeros(len(b),M,90)
        for i,a in enumerate(b):
            for k,sp in enumerate(a['spans']):pool[i,k,[j+90-len(a['ids']) for j in sp]]=1/len(sp)
        def tag(k):return torch.tensor([a[k]+[0]*(M-len(a[k])) for a in b],device=h.device)
        def pad(x):return F.pad(x,(0,0,90-x.shape[1],0))
        hs=[pool@pad(t[i]).float() for i in (8,16)]+[h[:,:M]]
        allx.append([F.layer_norm(x,(D,)).half() for x in hs]+[pad(t[23]),pool.half(),v[:,:M],tag('r'),tag('h'),tag('R')[:,:2],tag('P')[:,:2]])
    x=[torch.cat(i) for i in zip(*allx)]
    return (*attach(q,(x[2],*x[5:]),rows,9101),*x[:2],*x[3:5])

def features(q,b,k):
    if k=='B8':return b[7].float()
    if k=='B16':return b[8].float()
    if k!='E':return b[0].float()
    x,pool=b[9:11];valid=pool.sum(1)>0
    mask=valid[:,None,:]&torch.ones(90,90,dtype=torch.bool,device=x.device).tril()
    y,_=q.call(x,(valid.long().cumsum(1)-1).clamp_min(0),mask)
    return F.layer_norm(pool.float()@y.float(),(D,))
def step(m,k,h,b):
    _,c,v,r,p,rt,pt=b[:7]
    mask=v&(r>0)
    if k.startswith('B'):
        a,ptr=m(h,c,v)
        loss=F.cross_entropy(a[v],r[v])+F.cross_entropy(ptr[mask],p[mask])
        rec=h.new_zeros(())
    else:
        u,_,_=m.encode(h,c,v)
        a,ptr,x=m.decode(*u)
        rec=(1-F.cosine_similarity(x,c,dim=-1))[v].mean()+.1*F.mse_loss(x[v],c[v])
        loss=F.cross_entropy(a[v],r[v])+F.cross_entropy(ptr[mask],p[mask])+2*rec+10*((u[3].sum(1)/v.sum(1)-.18)**2).mean()
        loss=loss+.25*(m.objective(u,'R',rt,r,p)+m.objective(u,'P',pt,r,p))
        if k=='D':
            for y,t,w in zip((a,ptr),b[11:13],(v,mask)):
                loss=loss+2*F.kl_div((y[w]/2).log_softmax(-1),(t[w]/2).softmax(-1),reduction='batchmean')
    hit=(((a.argmax(-1)==r)&((ptr.argmax(-1)==p)|~mask))|~v).all(1)
    return loss,hit,rec
def fit(q,k,data,smoke):
    torch.manual_seed(9101)
    m=Direct() if k.startswith('B') else Grain('D1')
    if k=='E':m.lora=adapter()
    m.cuda()
    q.adapter=getattr(m,'lora',None)
    opt=torch.optim.AdamW(m.parameters(),lr=.0015)
    gen=torch.Generator(device='cuda').manual_seed(9101)
    tic=time.time();path=out/(k+'.pt');start=0
    if not smoke and path.exists():
        z=torch.load(path,map_location='cpu',weights_only=True)
        m.load_state_dict(z['model']);opt.load_state_dict(z['opt']);gen.set_state(z['gen'])
        torch.set_rng_state(z['cpu']);torch.cuda.set_rng_state(z['gpu']);start=z['i']
    for i in range(start,480 if smoke else 1200):
        ids=torch.arange(8,device='cuda') if smoke else torch.randint(len(data[0]),(40,),generator=gen,device='cuda')
        b=[x[ids] for x in data];opt.zero_grad(set_to_none=True)
        h=features(q,b,k)
        if i==0 and k=='E':
            diff=(h-b[0]).abs()[b[2]].mean()
            print('replay mae',float(diff.detach()));assert diff<.01
        loss,hit,rec=step(m,k,h,b);loss.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1,error_if_nonfinite=True)
        if i==0:
            assert norm>0 and m.ctx.weight.grad.norm()>0
            if k=='E':assert m.lora[1].weight.grad.norm()>0
            if not k.startswith('B'):assert m.pack.weight.grad.norm()>0 and m.rel[1].weight.grad.norm()>0
        opt.step()
        if smoke and (i+1)%40==0:
            print('gate',k,i+1,int(hit.sum()),float(rec.detach()))
            if hit.all() and rec<.12:return m.eval()
        if not smoke and (i+1)%400==0:
            torch.save(dict(model=m.state_dict(),opt=opt.state_dict(),i=i+1,gen=gen.get_state(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),path.with_suffix('.tmp'))
            os.replace(path.with_suffix('.tmp'),path)
            print('fit',k,i+1,float(loss.detach()),round(time.time()-tic,2))
    if smoke:raise RuntimeError('gate '+k)
    return m.eval()
@torch.no_grad()
def native(q,rows):
    prompts=[dict(ids=p) for a in rows for p in a['native']]
    outa=[]
    for j in range(0,len(prompts),16):
        h=q.start(prompts[j:j+16])[0]
        l=q.logits(h)
        outa.append(torch.stack([l[:,32]-l[:,33],l.argmax(-1).float()],1).cpu())
    return torch.cat(outa).reshape(-1,2,2).numpy()
@torch.no_grad()
def infer_all(q,k,m,b,reader,table):
    h=features(q,b,k);c,v=b[1:3]
    if k.startswith('B'):
        a,p=m(h,c,v);res={}
    else:
        u=m.encode(h,c,v)[0];a,p,x=m.decode(*u)
        res=evaluate(m,(h,*b[1:7]),None,reader,table)
        res['latent']=torch.cat([x,u[1],u[2]],-1).half().cpu().numpy()
    res.update(role=a.cpu().numpy(),head=p.cpu().numpy())
    return res
def main():
    out.mkdir(exist_ok=True);torch.set_num_threads(2)
    q=fetch();raw=json.load(open('data.json'));tr=raw['train'];te=raw['test']
    last=copy.copy(q);last.begin=23
    for smoke in (True,False):
        data=cache(q,tr[:8] if smoke else tr)
        if not smoke:
            ev=cache(q,te)
            reader=Reader('C')
            reader.load_state_dict(torch.load('C9101.pt',map_location='cpu',weights_only=True)['reader'])
            reader.cuda().eval().requires_grad_(False)
            table=F.normalize(q.e[:,:128].float(),dim=1).half().contiguous()
            np.savez_compressed(out/'A.npz',native=native(q,te))
        for k in ('B8','B16','B24','C','D','E'):
            m=fit(last,k,data,smoke)
            if k=='B16':
                with torch.no_grad():
                    teacher=[m(data[8][j:j+64].float(),data[1][j:j+64],data[2][j:j+64]) for j in range(0,len(data[0]),64)]
                    data=(*data,*(torch.cat(x) for x in zip(*teacher)))
            if smoke:continue
            batches=[infer_all(last,k,m,[a[j:j+40] for a in ev],reader,table) for j in range(0,len(te),40)]
            np.savez_compressed(out/(k+'.npz'),**{n:np.concatenate([b[n] for b in batches]) for n in batches[0] if n!='latent'})
        if smoke:print('all gates passed')
    print('peak',torch.cuda.max_memory_allocated())
if __name__=='__main__':main()
