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
            for k,span in enumerate(r['spans']):pool[i,k,[j+v for v in span]]=1/len(span)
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

class Adapter(nn.Module):
    def __init__(self):
        super().__init__()
        self.key=nn.Sequential(nn.LayerNorm(D),nn.Linear(D,64))
        self.role=nn.Sequential(nn.LayerNorm(D),nn.Linear(D,48),nn.Tanh())
        self.slot=nn.Parameter(torch.randn(3,16)*.4)
        self.read=nn.Linear(16,64)
        self.gate=nn.Linear(16,1)
        self.nextkey=nn.Parameter(torch.randn(1,1,64)*.3)
    def forward(self,h,features):
        context,_,valid=features
        r=self.role(h).view(-1,3,16)+self.slot
        k=torch.cat([self.nextkey.expand(h.size(0),-1,-1),self.key(context)],1)
        logits=self.read(r)@k.transpose(1,2)/8
        p=logits.masked_fill(~F.pad(valid,(1,0),value=True)[:,None],-torch.inf).softmax(-1)
        g=.15+.50*self.gate(r).sigmoid()
        return r,p,g
def build(base,features,p,g,mode):
    src=features[1]
    if mode=='swap':
        # Permute valid word values within each example, keeping P and role fixed.
        valid=features[2];idx=torch.arange(48,device=p.device)[None]
        src=src.gather(1,((idx+1)%valid.sum(1,keepdim=True))[:,:,None].expand_as(src))
    c=p@torch.cat([base[:,None],src],1)
    if mode=='full':g=torch.ones_like(g)
    if mode=='flat':c=c.mean(1,keepdim=True).expand_as(c);g=g.mean(1,keepdim=True).expand_as(g)
    return base[:,None]+g*(c-base[:,None])
def set_loss(p,gold):
    perms=torch.tensor(list(itertools.permutations(range(3))),device=p.device)
    targets=gold[:,perms]
    logp=p.clamp_min(1e-20).log()
    lp=logp[:,None].expand(-1,6,-1,-1).gather(-1,targets[...,None]).squeeze(-1)
    return -lp.sum(-1).logsumexp(1).mean()
def exact(p,gold):return (p.argmax(-1).sort(1).values==gold.sort(1).values).all(1)
