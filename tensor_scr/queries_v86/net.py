import torch,math,itertools,json
from torch import nn
import torch.nn.functional as F
from pathlib import Path
from safetensors.torch import load_file
D=896
class Qwen:
    # Frozen Qwen2.5-0.5B-Instruct. Explicit K/V so three rows form a causal block.
    def __init__(self,path,device):
        self.dtype=torch.float16 if device=='cuda' else torch.float32
        self.w={k:v.to(device=device,dtype=self.dtype) for k,v in load_file(str(path)).items()}
        self.e=self.w['model.embed_tokens.weight']
        self.freq=1e6**(-torch.arange(0,64,2,device=device).float()/64)
    def call(self,x,pos,mask,cache=None):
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



    def block(self,x,cache,layout='B',state=None,queries=None,cut=False):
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
            parts.append(queries);positions.append(ps[:,-1:]+torch.arange(2,device=dv))
        inp=torch.cat(parts,1).to(self.dtype);size=inp.size(1)
        mask=torch.zeros(n,size,l+size,dtype=torch.bool,device=dv)
        mask[:,:b,:l]=pref[:,None]
        mask[:,:b,l:l+b]=True
        if state is not None:
            mask[:,b,l+(b if cut else 0):l+b+1]=True
        if queries is not None:
            mask[:,-2:,:l]=pref[:,None]
            mask[:,-2:,l:l+b]=True
            # Q1 reads exactly the content's visible set, Q2 also sees both probes.
            mask[:,-1,-2:]=True
        h,full=self.call(inp,torch.cat(positions,1),mask,kv)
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

class Reader(nn.Module):
    def __init__(self):
        super().__init__()
        self.query=nn.Parameter(torch.zeros(D))
        self.prior=nn.Parameter(torch.zeros(2))
        self.state=nn.Parameter(torch.randn(1,1,D)*.018)
        self.d=small(D,D)
        self.e=small(D,D)
    def read(self,h,mode):
        if mode in 'AB':return h[:,:2].mean(1)
        if mode=='C':return h[:,1]
        if mode=='D':
            weights=(F.layer_norm(h[:,:2],(D,))@self.query+self.prior).softmax(1)
            d=(weights[:,:,None]*h[:,:2]).sum(1)
            return d+self.d(d)
        if mode=='E':return h[:,2]+self.e(h[:,2])
        raise ValueError(mode)
    def run(self,q,x,cache,cut=False):
        h,c=q.block(x,cache,state=self.state,cut=cut)
        return {k:self.read(h,k) for k in 'BCDE'},c

class Think(nn.Module):
    def __init__(self):
        super().__init__()
        self.queries=nn.Parameter(torch.stack([torch.zeros(D),torch.randn(D)*.016]))
        self.delta=small(3*D,2*D,256)
        self.r=nn.Linear(D,16);self.ptr=nn.Linear(16,2)
        self.gate=nn.Linear(16,1)
    def emit(self,q,x,c,reader,mode='C',early=True,zeroq=False):
        # Two temporary input vectors, present at every layer, no preliminary decode.
        probes=None
        if early:
            probes=torch.stack([x[:,-1]+self.queries[0],self.queries[1].expand(len(x),-1)],1)
            if zeroq:probes=probes*0
        use_state=mode=='E' and x.size(1)==2
        h,cache=q.block(x,c,state=reader.state if use_state else None,queries=probes)
        anchor=h[:,0] if x.size(1)==1 else reader.read(h,mode)
        a,b=h[:,-2:].unbind(1) if early else (anchor,anchor)
        y=self.delta(torch.cat([anchor,a,b],1)).reshape(-1,2,D)
        # Keep the first prediction close to the pretrained function.
        raw=torch.stack([anchor+.15*(a-h[:,x.size(1)-1]),b],1)+y
        r=self.r(F.layer_norm(raw,(D,))).tanh()
        p=self.ptr(r).softmax(-1)
        u=raw+.12*self.gate(r).sigmoid()*(p@raw-raw)
        return u,r,p,cache
    def roll(self,q,x,c,reader,steps,mode='C',early=True,edit='none'):
        results=[]
        for j in range(steps):
            u,r,p,c=self.emit(q,x,c,reader,mode,early,edit=='zeroq')
            logits=q.logits(u)
            x=((logits/.20).softmax(-1).to(q.dtype)@q.e).float()
            results.append((logits,x,p,u))
            if edit=='repeat':x=x[:,:1].expand(-1,2,-1)
            if edit=='reverse':x=x.flip(1)
        return results

def repel(x,targets):
    # No pressure for a genuine repeat. A margin, not forced orthogonality.
    valid=(targets[:,0]!=targets[:,1]).float()
    return ((cos(x[:,0],x[:,1])-.5).relu().square()*valid).mean()
