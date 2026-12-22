from train import *
from integration import *
class Repair(Stream):
    def __init__(self,a):
        super().__init__('full')
        for n,p in self.named_parameters():p.requires_grad_(n.startswith('select.'))
    def prefix(self,blocks):
        return self.kv(torch.cat(blocks,1)),blocks
    def forward(self,last,cache=None):
        # Only previous CRPs are cached; no persistent controller state.
        mem,history=cache if cache is not None else (None,[])
        history=history+[last]
        src=torch.stack(history,1)
        useful=self.select(src[...,:48].sum(2)).squeeze(-1).sigmoid()
        decay=torch.cumprod(1-useful.flip(1),1).flip(1)
        weights=useful*F.pad(decay[:,1:],(0,1),value=1)
        focus=(weights[:,:,None,None]*src).sum(1)
        # K/V correspond to submitted blocks, not focus. Shared scoring uses
        # the current query with no extra focus row written into the cache.
        item=self.kv(last)
        mem=item if mem is None else tuple(torch.cat([a,b],1) for a,b in zip(mem,item))
        k,v,p,valid=mem
        content=F.pad(focus[...,:48],(0,16))
        l=(self.q(content.sum(1))[:,None]*k).sum(-1)/math.sqrt(32)
        att=(l+10*(focus[:,:,49:].sum(1)[:,None]*p).sum(-1)+valid.squeeze(-1).clamp_min(1e-12).log()).softmax(1)
        ctx=(att[:,:,None]*v).sum(1)
        h=self.mix(torch.cat([self.local(content).sum(1),ctx],1))
        u=h[:,None]+self.query
        logits=self.out(u)
        q=(self.slot(u)@self.source(focus[...,:48]).transpose(1,2))/5
        w=torch.cat([q,self.empty(u),self.create(u)],-1).softmax(-1)
        pf=w[:,:,:4]@focus[...,48:]+F.pad(w[:,:,4:5],(0,15))+w[:,:,5:]*logits[...,48:].softmax(-1)
        logits=torch.cat([logits[...,:48],pf.clamp_min(1e-12).log()],-1)
        return torch.cat([q.softmax(-1) for q in fields(logits)],-1),self.stop(h)[:,0],(mem,history),logits,att
def repairloss(m,y,_):
    x=code(y)
    # Training-only supervision: event and movement relevant, unrelated reading irrelevant.
    target=x.new_tensor([0,1,1,0,0,0])[:,None].expand(-1,y.shape[1])
    scores=m.select(x[...,:48].sum(2)).squeeze(-1)
    return F.binary_cross_entropy_with_logits(scores,target)
def train(s,smoke):
    torch.manual_seed(s)
    m=Repair('full')
    q=torch.load(f'copy{s}.pt',map_location='cpu',weights_only=True)
    keys=m.load_state_dict(q['weights'],strict=False)
    assert not keys.unexpected_keys and all(k.startswith('select.') for k in keys.missing_keys)
    m.cuda()
    opt=torch.optim.AdamW(m.select.parameters(),lr=.01,fused=True)
    b=streams(8 if smoke else 8192,8008 if smoke else s+80,'full').cuda()
    gen=torch.Generator().manual_seed(s)
    f=out/f'full{s}.pt'
    start=0
    if not smoke and f.exists():
        ck=torch.load(f,map_location='cpu',weights_only=True)
        m.load_state_dict(ck['weights']);opt.load_state_dict(ck['opt']);start=ck['step']
        gen.set_state(ck['rng']);torch.set_rng_state(ck['cpu']);torch.cuda.set_rng_state(ck['gpu'])
    for i in range(start+1,401):
        y=b if smoke else b[:,torch.randint(8192,(128,),generator=gen).cuda()]
        opt.zero_grad(set_to_none=True)
        loss=repairloss(m,y,None)
        loss.backward()
        if i==1:assert m.select[0].weight.grad.norm()>0 and torch.isfinite(loss)
        opt.step()
        if smoke and i%25==0:
            ok=int(iscore(m,b).sum())
            plain=int(accuracy_repair(m,b).sum())
            print('gate',s,i,ok,plain)
            if ok==plain==8:return
        if not smoke and i%100==0:
            torch.save(dict(step=i,weights=m.state_dict(),opt=opt.state_dict(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state(),rng=gen.get_state()),f.with_suffix('.tmp'))
            os.replace(f.with_suffix('.tmp'),f)
            print('fit',s,i,float(loss.detach()))
    if smoke:raise RuntimeError('smoke failed')
@torch.no_grad()
def accuracy_repair(m,b):
    x=code(b);z,t,c,*_=m(x[1],m.prefix([x[0]]))
    p,r,*_=m(z,c)
    return exact(read(z),b[2])&exact(read(p),b[3])&(t<0)&(r>0)
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    for s in (7701,7702):train(s,True)
    for s in (7701,7702):train(s,False)
