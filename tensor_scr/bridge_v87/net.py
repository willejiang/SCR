import torch,math,itertools,json
from torch import nn
import torch.nn.functional as F
from pathlib import Path
from safetensors.torch import load_file
D=896
class Qwen:
    # Frozen Qwen2.5-0.5B-Instruct. Explicit K/V so four rows form a causal block.
    def __init__(self,path,device):
        self.dtype=torch.float16 if device=='cuda' else torch.float32
        self.w={k:v.to(device=device,dtype=self.dtype) for k,v in load_file(str(path)).items()}
        self.e=self.w['model.embed_tokens.weight']
        self.freq=1e6**(-torch.arange(0,64,2,device=device).float()/64)
    def call(self,x,pos,mask,cache=None,bridge=None):
        w=self.w
        theta=(pos.float()[:,:,None]*self.freq).repeat(1,1,2)[:,None]
        c,s=theta.cos().to(x.dtype),theta.sin().to(x.dtype)
        def rot(q):
            a,b=q.chunk(2,-1)
            return q*c+torch.cat([-b,a],-1)*s
        def norm(y,k):
            u=y.float()
            return (u*torch.rsqrt(u.square().mean(-1,keepdim=True)+1e-6)).to(y.dtype)*w[k+'.weight']
        state=[]
        for i in range(24):
            p=f'model.layers.{i}.'
            def lin(z,k):return F.linear(z,w[p+k+'.weight'],w.get(p+k+'.bias'))
            h=norm(x,p+'input_layernorm')
            q,k,v=[lin(h,'self_attn.'+t+'_proj').view(*h.shape[:2],-1,64).transpose(1,2) for t in 'qkv']
            q,k=rot(q),rot(k)
            if cache is not None:
                k,v=[torch.cat([a,b],2) for a,b in zip(cache[i],(k,v))]
            state.append((k,v))
            y=F.scaled_dot_product_attention(q,k.repeat_interleave(7,1),v.repeat_interleave(7,1),attn_mask=mask[:,None])
            x=x+lin(y.transpose(1,2).reshape_as(x),'self_attn.o_proj')
            h=norm(x,p+'post_attention_layernorm')
            x=x+lin(F.silu(lin(h,'mlp.gate_proj'))*lin(h,'mlp.up_proj'),'mlp.down_proj')
            if bridge is not None:x=bridge(i+1,x,lambda a:norm(a,'model.norm'))
        return norm(x,'model.norm'),state
    def logits(self,h):return (h.to(self.dtype)@self.e.T).float()
    def start(self,rows):
        n=len(rows);l=max(len(r['ids']) for r in rows)
        ids=torch.zeros(n,l,dtype=torch.long)
        valid=torch.zeros(n,l,dtype=torch.bool)
        pool=torch.zeros(n,48,l)
        for i,r in enumerate(rows):
            j=l-len(r['ids']);ids[i,j:]=torch.tensor(r['ids']);valid[i,j:]=True
            for k,span in enumerate(r.get('spans',[])):pool[i,k,[j+v for v in span]]=1/len(span)
        dev=self.e.device
        emb=self.e[ids.to(dev)]
        valid=valid.to(dev);pool=pool.to(dev)
        pos=(valid.long().cumsum(1)-1).clamp_min(0)
        allow=valid[:,None,:]&torch.ones(l,l,device=dev,dtype=torch.bool).tril()
        h,cache=self.call(emb,pos,allow)
        features=(pool@h.float(),pool@emb.float(),pool.sum(2)>0)
        return h[:,-1].float(),features,(valid,pos[:,-1:]+1,cache,0)
    def step(self,z,state):
        valid,pos,cache,count=state
        n,m,_=z.shape
        mask=torch.zeros(n,1,valid.size(1)+count+m,device=z.device,dtype=self.dtype)
        mask[:,:,:valid.size(1)].masked_fill_(~valid[:,None],-torch.inf)
        mask[:,:,valid.size(1):]=-math.log(m)
        h,cache=self.call(z.to(self.dtype),pos.expand(-1,m),mask,cache)
        return h.float().mean(1),(valid,pos+1,cache,count+m)
    def soft(self,logits):
        # FP32 full vocabulary distribution, no index dispatched to feedback.
        return ((logits/.1).softmax(-1).to(self.dtype)@self.e).float()



    def block(self,x,cache,layout='B',state=None,queries=None,cut=False,bridge=None):
        # x is either the current 2-row content or a singleton last prompt token.
        # state/queries are scratch only. No data row can attend to scratch.
        valid,pos,kv,count=cache
        n,b,_=x.shape
        l=valid.size(1)+count
        dv=x.device
        pref=F.pad(valid,(0,count),value=True)
        ps=pos+torch.arange(b,device=dv)
        if layout=='A':ps=ps[:,-1:].expand(-1,b)
        parts=[x];positions=[ps]
        if state is not None:
            parts.append(state.expand(n,1,-1));positions.append(ps[:,-1:])
        if queries is not None:
            parts.append(queries);positions.append(ps[:,-1:]+torch.arange(4,device=dv))
        inp=torch.cat(parts,1).to(self.dtype);size=inp.size(1)
        mask=torch.zeros(n,size,l+size,dtype=torch.bool,device=dv)
        mask[:,:b,:l]=pref[:,None]
        mask[:,:b,l:l+b]=True
        if state is not None:
            mask[:,b,l+(b if cut else 0):l+b+1]=True
        if queries is not None:
            mask[:,-4:,:l]=pref[:,None]
            mask[:,-4:,l:l+b]=True
            # Q1 reads exactly the content's visible set, Q2 also sees both probes.
            mask[:,-3:,-4:]=torch.ones(4,4,dtype=torch.bool,device=dv).tril()[1:]
        h,full=self.call(inp,torch.cat(positions,1),mask,kv,bridge)
        keep=[tuple(y[:,:,:l+b].contiguous() for y in layer) for layer in full]
        return h.float(),(valid,pos+b,keep,count+b)
    def prepare(self,rows):
        # Caches up to but not including last token. Its processing is fused with Q1/Q2.
        h,_,(valid,pos,kv,_)=self.start([dict(ids=r['ids'][:-1]) for r in rows])
        x=self.e[torch.tensor([r['ids'][-1] for r in rows],device=h.device)]
        return x[:,None].float(),(valid,pos,kv,0)

def kl(logits,target):
    return F.kl_div(logits.log_softmax(-1),target.softmax(-1),reduction='none').sum(-1)
def cos(a,b):return F.cosine_similarity(a,b,dim=-1)
def small(a,b,dim=128):
    layer=nn.Sequential(nn.LayerNorm(a),nn.Linear(a,dim),nn.SiLU(),nn.Linear(dim,b))
    nn.init.zeros_(layer[-1].weight);nn.init.zeros_(layer[-1].bias)
    return layer


class Think(nn.Module):
    def __init__(self,arm):
        super().__init__()
        self.arm=arm
        self.queries=nn.Parameter(torch.cat([torch.zeros(1,D),torch.randn(3,D)*.016]))
        self.delta=small(5*D,4*D,192)
        self.r=nn.Linear(D,16);self.ptr=nn.Linear(16,4)
        self.gate=nn.Linear(16,1)
        self.mix=nn.Parameter(torch.full((3,),-1.5))
        self.common=small(D,D,64)
    def emit(self,q,x,c,edit='normal'):
        probes=torch.cat([x[:,-1:],x.new_zeros(len(x),3,D)],1)+self.queries
        stages={'B':[12],'C':[8,16,20],'E':[8,16,20]}.get(self.arm,[])
        def bridge(i,y,norm):
            if i not in stages or edit=='cut':return y
            h=y[:,-4:].float()
            # logits of preceding rows at the same depth, no target or discrete selection
            pred=q.logits(norm(y[:,-4:-1]))
            z=((pred/.7).softmax(-1).to(q.dtype)@q.e).float()
            if edit=='shuffle':z=torch.cat([z[:,:1].roll(1,0),z[:,1:]],1)
            if edit=='zero12':z=torch.cat([z[:,:1]*0,z[:,1:]],1)
            scale=h[:,1:].square().mean(-1,keepdim=True).add(1e-8).sqrt().detach()
            shift=F.normalize(z,dim=-1)*math.sqrt(D)*scale*self.mix[stages.index(i)].sigmoid()
            return torch.cat([y[:,:-3],(h[:,1:]+shift).to(y.dtype)],1)
        h,cache=q.block(x,c,queries=probes,bridge=bridge)
        anchor=h[:,-5]
        a=h[:,-4:]
        v=torch.cat([(anchor+.15*(a[:,0]-anchor))[:,None],a[:,1:]],1)
        raw=v+self.delta(h[:,-5:].flatten(1)).view(-1,4,D)
        residual=raw-raw.mean(1,keepdim=True)
        if self.arm in 'DE':
            shared=raw.mean(1,keepdim=True)+self.common(raw.mean(1,keepdim=True))
            if edit=='meanonly':residual=residual*0
            if edit=='noS':shared=shared*0
            raw=shared+residual
        r=self.r(F.layer_norm(raw,(D,))).tanh()
        p=self.ptr(r).softmax(-1)
        u=raw+.12*self.gate(r).sigmoid()*(p@raw-raw)
        return u,p,residual,cache
    def roll(self,q,x,c,n,edit='normal'):
        seq=[]
        for j in range(n):
            u,p,d,c=self.emit(q,x,c,edit)
            s=q.logits(u)
            x=((s/.2).softmax(-1).to(q.dtype)@q.e).float()
            seq.append((s,x,p,u,d))
            if edit=='repeat':x=x[:,:1].expand_as(x)
        return seq

def diversity(d,y):
    a=F.normalize(d,dim=-1)
    # centered residuals sum to zero, cannot all be orthogonal
    valid=y[:,:,None]!=y[:,None,:]
    return ((a@a.transpose(1,2)).square()*valid).sum()/valid.sum().clamp_min(1)
