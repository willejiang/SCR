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
        for i in range(getattr(self,"begin",0),24):
            p=f'model.layers.{i}.'
            def lin(z,k):
                y=F.linear(z,w[p+k+".weight"],w.get(p+k+".bias"))
                if i==23 and k=="self_attn.v_proj" and getattr(self,"adapter",None) is not None:y=y+self.adapter(z.float()).to(y.dtype)
                return y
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
    def start(self,rows,bridge=None):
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
        h,cache=self.call(emb,pos,allow,bridge=bridge)
        features=(pool@h.float(),pool@emb.float(),pool.sum(2)>0)
        return h[:,-1].float(),features,(valid,pos[:,-1:]+1,cache,0)

import hashlib,time,os,sys
out=Path('artifacts')
def fetch():
    import requests
    f=Path('model.safetensors')
    if not f.exists():
        url='https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/resolve/7ae557604adf67be50417f59c2c2f167def9a775/model.safetensors'
        for retry in range(3):
            try:
                with requests.get(url,stream=True,timeout=120) as r:
                    r.raise_for_status()
                    with f.open('wb') as fp:
                        for b in r.iter_content(2**20):fp.write(b)
                break
            except Exception as e:print(type(e).__name__)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
    return Qwen(f,'cuda')
