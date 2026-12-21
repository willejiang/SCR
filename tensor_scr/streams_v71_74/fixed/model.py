import torch
from torch import nn
import torch.nn.functional as F
from cases import WIDTHS

ARMS=('multi','crp','nop')
MODES=('baseline','consistent')
def mlp(a,b,c):return nn.Sequential(nn.Linear(a,b),nn.SiLU(),nn.Linear(b,c))

class Net(nn.Module):
    def __init__(self,arm):
        super().__init__()
        self.arm=arm
        self.first=nn.Embedding(5,8)
        self.second=nn.Embedding(5,8)
        self.mass=nn.Embedding(6,16)
        self.color=nn.Embedding(2,8)
        self.priority=nn.Embedding(2,8)
        self.kind=nn.Embedding(3,16)
        self.item=mlp(48,64,64)
        self.obs=mlp(48,64,64)
        self.norm=nn.LayerNorm(64)
        self.q=nn.Linear(16 if arm=='crp' else 64,32)
        self.k=nn.Linear(16 if arm=='crp' else 64,32)
        self.v=nn.Linear({'multi':64,'crp':32,'nop':48}[arm],48)
        self.gate=nn.Linear(64 if arm=='multi' else 16,48)
        self.read=nn.Linear(64 if arm=='multi' else 16,2)
        self.update=mlp(112,{'crp':160,'nop':144,'multi':131}[arm],128)
        self.post=nn.LayerNorm(64)
        self.decoder=mlp(128,96,sum(WIDTHS))

    def tag(self,t):
        return torch.cat([self.first(t//5),self.second(t%5)],-1)

    def channels(self,z):
        if self.arm=='crp': return z[...,:32],z[...,32:48],z[...,48:]
        if self.arm=='nop': return z[...,:48],z[...,48:],z
        return z,z,z
    def readout(self,z):
        _,r,_=self.channels(z)
        a=self.read(r).transpose(1,2).softmax(-1)
        return self.decoder((a@z).flatten(1)).split(WIDTHS,-1)

    def start(self,x):
        color,tag,mass,priority=x.unbind(-1)
        z=self.norm(self.item(torch.cat([self.color(color),self.tag(tag),self.mass(mass),self.priority(priority)],-1)))
        return z,self.readout(z)

    def advance(self,z,o,mode):
        kind,tag,mass=o.unbind(-1)
        ok=(kind==2).unsqueeze(1)
        src=self.norm(self.obs(torch.cat((self.kind(kind),self.tag(tag)*ok,self.mass(mass)*ok),-1)))
        c,r,p=self.channels(torch.cat([z,src[:,None,:]],1))
        att=(self.q(p[:,:2]) @ self.k(p).transpose(1,2) / 32**.5).softmax(-1)
        ctx=att @ (self.v(c)*self.gate(r).sigmoid())
        y,h=self.update(torch.cat((z,ctx),-1)).chunk(2,-1)
        candidate=self.post(z+h.sigmoid()*y)
        w=att[:,:,2:3]
        if mode=='soft': new=z+w*(candidate-z)
        elif mode=='global': new=z+w.mean(1,keepdim=True)*(candidate-z)
        elif mode=='dense': new=candidate
        else: raise ValueError(mode)
        return new,self.readout(new),w.squeeze(-1)

def predict(scores):
    return torch.stack([x.argmax(-1) for x in scores],1)

def loss(scores,target):
    return F.cross_entropy(torch.cat([F.pad(t,(0,6-t.shape[1]),value=-1e4) for t in scores]),target.T.reshape(-1))

@torch.no_grad()
def reference(m,x,ys):
    # Labels only in train. Reassemble the complete scene in the original
    # record order. No gradients and no overwrites of the recurrent state.
    src=x.unsqueeze(0).expand(len(ys),-1,-1,-1).clone()
    src[:,:,:,2]=ys[:,:,4:6].gather(2,src[:,:,:,0])
    return m.start(src.flatten(0,1))[0].view(len(ys),len(x),2,64)

def objective(m,b,mode):
    x,obs,y=b
    z,h=m.start(x)
    losses=[loss(h,y[0])]
    states=[]
    for t,o in enumerate(obs):
        z,h,_=m.advance(z,o,'soft')
        states.append(z)
        losses.append(loss(h,y[t+1]))
    ce=torch.stack(losses).mean()
    if mode=='baseline':return ce
    assert mode=='consistent'
    target=reference(m,x,y[1:])
    return ce + 0.5*F.mse_loss(torch.stack(states),target)
