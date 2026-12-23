import torch, math
from torch import nn
import torch.nn.functional as F
import numpy as np
from typing import NamedTuple
# A random 32-bit signature per record, independent of chronology and values.
tags=np.random.default_rng(981).choice([-1.,1.],(16384,32)).astype('f')
assert len(np.unique(tags,axis=0))==len(tags)
class Batch(NamedTuple):
    x:torch.Tensor
    event:torch.Tensor
    ask:torch.Tensor
    motion:torch.Tensor
    end:torch.Tensor
    addr:torch.Tensor
    info:np.ndarray
def batch(n,l,seed,dev='cpu',test=False,bob=False):
    g=np.random.default_rng(seed)
    i=np.arange(n);j=np.arange(l)
    ids=np.stack([g.choice(8192,l,replace=False) for _ in i])+8192*int(test)
    a=g.integers(2,9,(n,l))
    b=2+(a-2+g.integers(1,7,(n,l)))%7
    mode=i%3 if test else g.integers(3,size=n)
    t=np.choose(mode,[g.integers(l,size=n),i*0,i*0+l-1])
    p=g.integers(1,3,n);d=g.integers(-1,2,n);actor=g.integers(10,13,n)
    if bob:
        p[:]=1;d[:]=1;actor[:]=10;mode[:]=0;t[:]=l//2
        a[:,l//2]=3;b[:,l//2]=7
        if l>1:a[:,-1]=6;b[:,-1]=2
    x=np.zeros((n,l,4,64),'f')
    for h,v in enumerate((a,b)):
        x[i[:,None],j,h,v]=1;x[:,:,h,33]=1;x[:,:,h,49+h]=1
    x[:,:,2,:32]=tags[ids];x[:,:,2,41]=1;x[:,:,2,48]=1
    x[:,:,3,[0,32,48]]=1
    perm=g.random((n,l,4)).argsort(-1)
    x=x[i[:,None,None],j[:,None],perm]
    addr=t*4+(perm[i,t]==p[:,None]-1).argmax(1)
    ask=np.zeros((n,64),'f');ask[:,:32]=tags[ids[i,t]]*(mode==0)[:,None];ask[i,42+mode]=1
    def block(*rows):
        z=np.zeros((n,4,64),'f')
        for r,(c,h,k) in enumerate((*rows,(0,0,0))):
            z[i,r,c]=1;z[i,r,32+h]=1;z[i,r,48+k]=1
        return z
    event=block((actor,2,0),(np.choose(d+1,[13,15,14]),3,0),(16,4,p))
    event=event[i[:,None],g.random((n,4)).argsort(1)]
    motion=block((17,5,0),(16,4,p),(np.choose(d+1,[18,20,19]),6,0))
    end=block((16,4,p),(np.where(p==1,a[i,t],b[i,t])+d,8,0),(21,7,0))
    info=np.column_stack([mode,t,p,d,actor,ids,a,b])
    return Batch(*(torch.as_tensor(v,device=dev) for v in (x,event,ask,motion,end,addr)),info)

def heads(x):return x.view(*x.shape[:2],4,16).transpose(1,2)
def rope(x,pos):
    w=10000.**(-torch.arange(8,device=x.device)/8)
    angle=pos[:,None]*w
    a,b=x.chunk(2,-1)
    return torch.cat([a*angle.cos()-b*angle.sin(),a*angle.sin()+b*angle.cos()],-1)
class Layer(nn.Module):
    def __init__(self):
        super().__init__()
        self.qkv=nn.Linear(64,192);self.out=nn.Linear(64,64)
        self.n=nn.LayerNorm(64);self.ff=nn.Sequential(nn.LayerNorm(64),nn.Linear(64,160),nn.GELU(),nn.Linear(160,64))
    def forward(self,x,pos,mask,cache=None):
        q,k,v=map(heads,self.qkv(self.n(x)).chunk(3,-1))
        q,k=rope(q,pos),rope(k,pos)
        if cache is not None:k,v=[torch.cat([u,t],2) for u,t in zip(cache,(k,v))]
        y=F.scaled_dot_product_attention(q,k,v,attn_mask=mask)
        x=x+self.out(y.transpose(1,2).reshape_as(x))
        return x+self.ff(x),(k,v)
def prob(x):return torch.cat([v.softmax(-1) for v in x.split([32,16,16],-1)],-1)
def mlp(a,b,c):return nn.Sequential(nn.Linear(a,b),nn.GELU(),nn.Linear(b,c))
class Net(nn.Module):
    def __init__(self,arm):
        super().__init__()
        self.arm=arm
        self.gen=mlp(64,128,256)
        self.decode=mlp(96,192,256)
        self.q=nn.Linear(128,64);self.k=nn.Linear(64,64)
        if arm!='A':
            self.input=nn.Linear(64,64)
            self.layers=nn.ModuleList([Layer() for _ in range(3)])
            self.norm=nn.LayerNorm(64)
        if arm=='D':
            self.link=nn.Linear(128,64)
            self.record=nn.Linear(64,64)
    def encode(self,x,cache=None):
        b,l=x.shape[:2]
        h=x.flatten(1,2)
        if self.arm=='A':return h,None
        h=self.input(h)
        start=0 if cache is None else cache[0][0].size(2)//4
        pos=torch.arange(start+l,device=x.device).repeat_interleave(4)
        tail=pos[start*4:]
        updated=[]
        for r,m in enumerate(self.layers):
            # Same-concept binding then two unrestricted block-causal layers.
            mask=tail[:,None]==pos if r==0 else tail[:,None]>=pos
            h,kv=m(h,tail,mask,None if cache is None else cache[r])
            updated.append(kv)
        return self.norm(h),updated
    def forward(self,x,event,ask,z=None,override=None,encoded=None):
        b,l=x.shape[:2]
        if z is None:z=prob(self.gen(event.sum(1)).view(b,4,64))
        # Only the emitted probabilities, never event labels or pre-softmax state.
        pooled=z.sum(1)
        u=torch.cat([ask,pooled],1)
        h=self.encode(x)[0] if encoded is None else encoded
        rows=x.flatten(1,2)
        prior=10*(pooled[:,None,49:]*rows[:,:,49:]).sum(-1)-40*rows[:,:,32]
        q=self.q(u);k=self.k(h)
        record=None
        if self.arm=='B':
            scores=(heads(q[:,None])*heads(k)).sum(-1)/4
            att=(scores+prior[:,None]).softmax(-1)
        else:
            scores=(q[:,None]*k).sum(-1)/8+prior
            if self.arm=='D':
                rk=self.record(h.view(b,l,4,64).mean(2))
                record=((self.link(u)[:,None]*rk).sum(-1)/8).softmax(-1)
                att=(record[:,:,None]*scores.view(b,l,4).softmax(-1)).flatten(1)[:,None]
            else:att=scores.softmax(-1)[:,None]
        read=att.mean(1) if override is None else override
        value=(read[:,None]@rows[:,:,:32]).squeeze(1)
        y=prob(self.decode(torch.cat([pooled,value],1)).view(b,4,64))
        return z,y,att,record
def ce(p,y):return -(p.clamp_min(1e-12).log()*y).sum((1,2)).mean()
def loss(m,o,t):
    z,y,a,r=o
    v=ce(z,t.motion)+ce(y,t.end)
    if m.arm in 'CD':
        v=v-FixLog(a.mean(1),t.addr)
        if r is not None:v=v-FixLog(r,t.addr//4)
    return v
def FixLog(p,i):return p.gather(1,i[:,None]).clamp_min(1e-12).log().mean()
def ids(z):return torch.stack([q.argmax(-1) for q in z.split([32,16,16],-1)],-1)
def exact(z,g):return (ids(z)==ids(g)).all((1,2))
