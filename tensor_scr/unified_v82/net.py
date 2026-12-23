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

def spin(x,pos):
    # Half the read channels support position-independent signature matches.
    return torch.cat([rope(x,pos)[...,:4],x[...,4:8],rope(x,pos)[...,8:12],x[...,12:]],-1)
class Net(nn.Module):
    def __init__(self,arm):
        super().__init__()
        self.arm=arm
        self.input=nn.Linear(64,64)
        self.layers=nn.ModuleList([Layer() for _ in range(3)])
        self.norm=nn.LayerNorm(64)
        self.q=nn.Linear(128,64)
        self.k=nn.Linear(64,64)
        self.head=mlp(160,192,257)
    def append(self,x,cache=None):
        # Every block passes through the same stack. Cache contains only
        # per-layer K,V and read keys/values constructed from submitted blocks.
        layers,keys,values=(None,None,None) if cache is None else cache
        b,l=x.shape[:2]
        start=0 if keys is None else keys.size(2)//4
        pos=torch.arange(start+l,device=x.device).repeat_interleave(4)
        tail=pos[start*4:]
        raw=x.flatten(1,2)
        h=self.input(raw);updated=[]
        for i,m in enumerate(self.layers):
            mask=tail[:,None]==pos if i==0 else tail[:,None]>=pos
            h,kv=m(h,tail,mask,None if layers is None else layers[i])
            updated.append(kv)
        h=self.norm(h)
        k=spin(heads(self.k(h)),tail)
        if keys is not None:
            k=torch.cat([keys,k],2)
            raw=torch.cat([values,raw],1)
        return h[:,-4:],(updated,k,raw)
    def step(self,x,cache=None,override=None,shift=0):
        h,c=self.append(x,cache)
        raw=c[2];past=raw[:,:-4]
        u=torch.cat([h.mean(1),raw[:,-4:].sum(1)],1)
        pos=torch.tensor([raw.size(1)//4-1+shift],device=x.device)
        q=spin(heads(self.q(u)[:,None]),pos)
        score=(q*c[1][:,:,:-4]).sum(-1)/4
        if self.arm=='C':score=score.sum(1,keepdim=True)/2
        bias=10*(past[...,49:]*u[:,None,-15:]).sum(-1)-40*past[...,32]
        a=(score+bias[:,None]).softmax(-1)
        w=a.mean(1) if override is None else override
        value=(w[:,None]@past[:,:,:32]).squeeze(1)
        logits=self.head(torch.cat([u,value],1))
        return prob(logits[:,:256].reshape(-1,4,64)),logits[:,256],a,c
    def prefix(self,x,event,ask):
        action=event+event[...,32:33]*(ask[:,None]-event)
        return torch.cat([x,action[:,None]],1)
    def forward(self,x,event,ask,z=None):
        z0,s,_,c=self.step(self.prefix(x,event,ask))
        if z is None:z=z0
        y,d,a,_=self.step(z[:,None],c)
        return z,y,a,torch.stack([s,d],1)
def ce(p,y):return -(p.clamp_min(1e-12).log()*y).sum((1,2)).mean()
def loss(m,o,t):
    z,y,a,s=o
    return ce(z,t.motion)+ce(y,t.end)-a.mean(1).gather(1,t.addr[:,None]).clamp_min(1e-12).log().mean()+F.softplus(s[:,0]).mean()+F.softplus(-s[:,1]).mean()
def ids(z):return torch.stack([q.argmax(-1) for q in z.split([32,16,16],-1)],-1)
def exact(z,g):return (ids(z)==ids(g)).all((1,2))
