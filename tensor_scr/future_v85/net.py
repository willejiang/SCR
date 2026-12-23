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


    def advance(self,z,state,k):
        valid,pos,cache,count=state
        n,m,_=z.shape
        mask=torch.zeros(n,1,valid.size(1)+count+m,device=z.device,dtype=self.dtype)
        mask[:,:,:valid.size(1)].masked_fill_(~valid[:,None],-torch.inf)
        # A block represents k teacher positions, including when k != 3.
        mask[:,:,valid.size(1):]=math.log(k/m)
        h,cache=self.call(z.to(self.dtype),(pos+k-1).expand(-1,m),mask,cache)
        return h.float().mean(1),(valid,pos+k,cache,count+m)

class Future(nn.Module):
    # h = current Qwen state. Retain it as an explicit positive control.
    def __init__(self):
        super().__init__()
        self.norm=nn.LayerNorm(D)
        self.mlp=nn.Sequential(nn.Linear(D,384),nn.SiLU(),nn.Linear(384,2*D))
        self.role=nn.Linear(D,48)
        self.route=nn.Linear(16,3)
        self.gate=nn.Linear(16,1)
        self.mid=nn.Sequential(nn.LayerNorm(D),nn.Linear(D,192),nn.SiLU(),nn.Linear(192,D))
        self.width=nn.Parameter(torch.randn(2,D)*.1)
        nn.init.zeros_(self.mlp[-1].weight);nn.init.zeros_(self.mlp[-1].bias)
        nn.init.zeros_(self.mid[-1].weight);nn.init.zeros_(self.mid[-1].bias)
    def emit(self,h,k):
        u=self.norm(h)+self.width[k//2-1]
        r=self.role(u).view(-1,3,16).tanh()
        p=self.route(r).softmax(-1)
        delta=self.mlp(u).view(-1,2,D)
        c=torch.cat([h[:,None],h[:,None]+delta],1)
        return c,r,p
    def read(self,z,mode='normal'):
        c,r,p=z
        if mode=='first':return c[:,:1].expand(-1,3,-1)
        if mode=='flat':return c.mean(1,keepdim=True).expand(-1,3,-1)
        if mode=='noP':return c
        return c+.35*self.gate(r).sigmoid()*(p@c-c)
    def translate(self,z,k,mode='normal'):
        # Parallel observer; no prompt, KV, teacher, or previous decoded IDs.
        u=self.read(z,mode)
        a,b,d=u.unbind(1)
        if k==2:return torch.stack([a,(b+d)*.5],1)
        mid=(b+d)*.5
        return torch.stack([a,b,mid+self.mid(mid),d],1)
    def feedback(self,q,z,mode='normal'):
        u=self.read(z,mode)
        # Soft vocabulary bridge, computed for three rows in parallel.
        logits=q.logits(u)
        return ((logits/.25).softmax(-1).to(q.dtype)@q.e).float()

def kl(pred,ref):
    return F.kl_div(pred.log_softmax(-1),ref.softmax(-1),reduction='none').sum(-1)
def simulate(q,m,h,c,k,steps,mode='normal'):
    result=[]
    for j in range(steps):
        z=m.emit(h,k)
        v=m.feedback(q,z,mode)
        h,c=q.advance(v,c,k)
        result.append((z,h))
    return result
