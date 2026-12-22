import torch, itertools, math
from torch import nn
import torch.nn.functional as F
from pathlib import Path
import numpy as np
perms=torch.tensor(list(itertools.permutations(range(4))))
# Controlled codec. C 1..9 position,10..12 person,13..14 push,15 blocked,
# 16 box,17 move,18..20 direction(left/right/stay),21 at. P0 null; 1..15 referents.
def rows(*args):
    n=len(args[0][0]); y=np.zeros((n,4,3),dtype=np.int64)
    for i,r in enumerate(args):
        for j,c in enumerate(r):y[:,i,j]=c
    return y

def data(n,seed,split='train',arm='ref',fixed=None):
    rng=np.random.default_rng(seed)
    # Held-out unordered start pair. Separate actors, bindings and directions.
    pairs=[(i,j) for i in range(2,9) for j in range(2,9) if abs(i-j)>=2 and
           (('test' if (i+j)%5==0 else 'dev' if (i+j)%5==1 else 'train')==split or split=='novel')]
    a,b=np.array(pairs)[rng.integers(len(pairs),size=n)].T
    ids=np.arange(9,16) if split=='novel' else np.arange(1,9)
    u,v=ids[rng.random((n,len(ids))).argsort(1)[:,:2]].T
    actor=rng.integers(10,13,n)
    d=rng.choice([-1,1,0],n,p=[.4,.4,.2])
    if fixed is not None:
        a,b,u,v,d,actor=(np.full(n,z) for z in fixed)
    scene=rows((a,1,u),(b,1,v))
    event=rows((actor,2,0),(np.where(d==0,15,13+(d==1)),3,0),(a*0+16,4,u))
    motion=rows((a*0+16,4,u),(a*0+17,5,0),(np.where(d==0,20,18+(d==1)),6,0))
    end=rows((a*0+16,4,u),(a*0+21,7,0),(a+d,8,0))
    seq=[scene,event,motion,end] if arm!='state' else [scene,event,rows((a+d,1,u),(b,1,v))]
    return torch.tensor(np.stack([q[np.arange(n)[:,None],rng.random((n,4)).argsort(1)] for q in seq]))
def code(y):
    return torch.cat([F.one_hot(y[...,i],k).float() for i,k in enumerate((32,16,16))],-1)
def fields(z):
    return z.split([32,16,16],-1)
def read(z):
    return torch.stack([q.argmax(-1) for q in fields(z)],-1)
def exact(y,g):
    def key(t):return (t[...,0]*256+t[...,1]*16+t[...,2]).sort(-1).values
    return (key(y)==key(g)).all(-1)
def mlp(a,b,c):return nn.Sequential(nn.Linear(a,b),nn.GELU(),nn.Linear(b,c))
class Model(nn.Module):
    def __init__(self,arm='ref'):
        super().__init__();self.arm=arm
        self.k=nn.Linear(64,32);self.q=nn.Linear(64,32)
        self.val=nn.Linear(64,48)
        self.local=mlp(64,96,64)
        self.mix=mlp(64+48,128,96)
        self.query=nn.Parameter(torch.randn(4,96)*.4)
        self.out=mlp(96,128,64);self.stop=nn.Linear(96,1)
    def kv(self,z):
        return self.k(z),self.val(z),z[...,49:],1-z[...,:1]
    def forward(self,last,cache=None):
        # Only the current submitted block is appended. No query or hidden output is retained.
        entry=self.kv(last)
        mem=entry if cache is None else tuple(torch.cat([a,b],1) for a,b in zip(cache,entry))
        k,v,p,valid=mem
        pooled=last.sum(1)
        logit=(self.q(pooled)[:,None]*k).sum(-1)/math.sqrt(32)
        if self.arm!='plain':
            logit=logit+10*(pooled[:,None,49:]*p).sum(-1)
        at=(logit+valid.squeeze(-1).clamp_min(1e-12).log()).softmax(1)
        context=(at[:,:,None]*v).sum(1)
        h=self.mix(torch.cat([self.local(last).sum(1),context],1))
        logits=self.out(h[:,None]+self.query)
        z=torch.cat([q.softmax(-1) for q in fields(logits)],-1)
        return z,self.stop(h)[:,0],mem,logits,at
def objective(net,y,teacher=False):
    x=code(y);last=x[1];cache=net.kv(x[0]);cost=0
    for i in range(2,len(x)):
        z,stop,cache,l,_=net(last,cache)
        ref=x[i]
        lp=torch.cat([u.log_softmax(-1) for u in fields(l)],-1)
        table=-(lp@ref.transpose(1,2))
        ix=perms.to(y.device)
        match=table[:,torch.arange(4,device=y.device),ix].mean(-1)
        cost=cost+match.min(1).values.mean()+.2*F.binary_cross_entropy_with_logits(stop,torch.full_like(stop,float(i==len(x)-1)))
        last=x[i] if teacher else z
    return cost/(len(x)-2)
@torch.no_grad()
def accuracy(m,y):
    x=code(y);mem=m.kv(x[0]);last=x[1];ok=[]
    for i in range(2,len(x)):
        last,stop,mem,*_=m(last,mem)
        ok.append(exact(read(last),y[i])&((stop>0)==(i==len(x)-1)))
    return torch.stack(ok).all(0)
