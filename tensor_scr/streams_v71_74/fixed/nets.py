import torch
from torch import nn
import torch.nn.functional as F
import numpy as np
from model import Net,mlp,predict,loss
from cases import make,pack,truth,WIDTHS

arms=['cont','idem','local','long','combo','joint','split','demo','history','tokens']
def depth(a):return 12 if a in ('long','combo','history','tokens') else 2
def batch(a,n,T,seed,split='train',style='training'):
    x,o,g=make(split,n,T,seed,style)
    rng=np.random.default_rng(seed+250)
    if style=='training':
        mask=rng.random(o.shape[:2])<.3
        o[:,:,0][mask]=2
        o[:,:,1][mask]=np.where(rng.random(mask.sum())<.5,(g[0,:,0]*5+g[0,:,1])[np.where(mask)[1]],(g[0,:,2]*5+g[0,:,3])[np.where(mask)[1]])
    else:mask=np.zeros(o.shape[:2],bool)
    if a not in ('joint','split') and style!='training':return x,o,g
    tags=np.stack([g[0,:,0]*5+g[0,:,1],g[0,:,2]*5+g[0,:,3]],1)
    wt=g[0,:,4:6]+1
    for t,b in enumerate(o):
        if a in ('joint','split'):
            swap=(rng.random(n)<.55 if t==0 else np.zeros(n,bool)) if style=='training' else np.full(n,t%128==0)
            b[swap]=[3,0,0]
            tags[swap]=tags[swap,::-1]
        hit=(b[:,0,None]==2)&(tags==b[:,1,None])
        repeat=mask[t]&(b[:,0]==2)
        b[repeat,2]=(wt*hit).sum(1)[repeat]-1
        wt=np.where(hit,b[:,2,None]+1,wt)
        g[t+1]=truth(tags,wt,g[0,:,8])
    return x,o,g

class Stream(Net):
    def __init__(self,a):
        super().__init__('crp')
        self.a=a
        if a in ('joint','split'):
            d=16 if a=='split' else 64
            self.swap=mlp(2*d,128,d)
            if a=='split':
                self.address=nn.Sequential(nn.Linear(16,16),nn.LayerNorm(16))
                self.idhead=nn.Linear(16,10)
        if a=='history':
            self.hq=nn.Linear(64,16)
            self.hk=nn.Linear(64,16)
            self.hv=nn.Linear(64,64)
            nn.init.zeros_(self.hv.weight);nn.init.zeros_(self.hv.bias)
        if a=='tokens':
            self.serial=nn.TransformerEncoderLayer(16,2,48,0.,batch_first=True)
            self.pos=nn.Parameter(torch.randn(3,16)*.1)
            self.register_buffer('mask',torch.ones(3,3,dtype=torch.bool).triu(1))
    def start(self,x):
        if self.a!='split':return super().start(x)
        color,tag,mass,pr=x.unbind(-1)
        raw=torch.cat([self.color(color),torch.zeros_like(self.tag(tag)),self.mass(mass),self.priority(pr)],-1)
        z=torch.cat([self.norm(self.item(raw))[...,:48],self.address(self.tag(tag))],-1)
        return z,self.readout(z)
    def readout(self,z):
        if self.a!='split':return super().readout(z)
        weights=self.read(z[...,32:48]).transpose(1,2).softmax(-1)
        ordered=weights@z
        ids=self.idhead(ordered[...,48:]).flatten(1)
        masked=torch.cat([ordered[...,:48],torch.zeros_like(ordered[...,48:])],-1)
        return torch.cat([ids,self.decoder(masked.flatten(1))[:,20:]],1).split(WIDTHS,-1)
    def step(self,z,o,hist,diag=''):
        kind,tag,mass=o.unbind(-1)
        ok=(kind==2).unsqueeze(1)
        fields=[self.kind(kind.clamp_max(2)),self.tag(tag)*ok,self.mass(mass)*ok]
        if self.a=='tokens':
            raw=self.serial(torch.stack(fields,1)+self.pos,src_mask=self.mask).flatten(1)
        else:raw=torch.cat(fields,-1)
        src=self.norm(self.obs(raw))
        if self.a=='split':src=torch.cat([src[:,:48],self.address(self.tag(tag))*ok],1)
        c,r,p=self.channels(torch.cat([z,src[:,None,:]],1))
        att=(self.q(p[:,:2]) @ self.k(p).transpose(1,2) / 32**.5).softmax(-1)
        ctx=att @ (self.v(c)*self.gate(r).sigmoid())
        y,h=self.update(torch.cat((z,ctx),-1)).chunk(2,-1)
        if self.a=='history' and hist and diag!='nohist':
            past=torch.stack(hist[-8:],2)
            alpha=((self.hq(z)[:,:,None]*self.hk(past)).sum(-1)/4).softmax(-1)
            y=y+(alpha.unsqueeze(-1)*self.hv(past-z[:,:,None])).sum(2)
        candidate=self.post(z+h.sigmoid()*y)
        w=att[:,:,2:3]
        if diag=='top':w=w*(w==w.amax(1,keepdim=True))
        new=z+w*(candidate-z)
        cut={'C':0,'R':32,'P':48}
        if diag in cut:
            j=cut[diag];k=32 if j==0 else j+16
            new=torch.cat([new[...,:j],z[...,j:k],new[...,k:]],-1)
        if self.a in ('local','combo','split') or diag=='RP':
            new=torch.cat([new[...,:32],z[...,32:]],-1)
        if self.a in ('joint','split'):
            v=z[...,48:] if self.a=='split' else z
            change=self.swap(torch.cat([v,v.flip(1)],-1))
            if self.a=='split':change=torch.cat([z[...,:48],change],-1)
            new=torch.where((kind==3)[:,None,None],change,new)
        return new,w
    def objective(self,b):
        x,o,g=b
        z,_=self.start(x);states=[z];terms=[]
        for pkt in o:
            new,_=self.step(z,pkt,states[:-1])
            if self.a in ('idem','combo'):
                twice,_=self.step(new,pkt,[])
                terms.append(F.mse_loss(twice,new.detach()))
            states.append(new);z=new
        st=torch.stack(states)
        ce=loss(self.readout(st.flatten(0,1)),g.flatten(0,1))
        with torch.no_grad():
            xx=x[None].expand(len(o),-1,-1,-1).clone()
            xx[:,:,:,2]=g[1:,:,4:6].gather(2,xx[:,:,:,0])
            tags=g[1:,:,:4:2]*5+g[1:,:,1:4:2]
            xx[:,:,:,1]=tags.gather(2,xx[:,:,:,0])
            target=self.start(xx.flatten(0,1))[0].reshape_as(st[1:])
        return ce+.5*F.mse_loss(st[1:],target)+(.5*torch.stack(terms).mean() if terms else 0)

# Temporary aliases point to actual sensor IDs via demonstrations. Candidates
# come from the two shuffled input records. A missing demonstration has no key.
class Demo(nn.Module):
    def __init__(self):
        super().__init__()
        self.digit=nn.Embedding(5,12)
        self.query=nn.Linear(24,24)
        self.key=nn.Linear(24,24)
    def enc(self,a):return torch.cat([self.digit(a//5),self.digit(a%5)],-1)
    def forward(self,q,keys,seen):
        s=self.query(self.enc(q))@self.key(self.enc(keys)).transpose(1,2)/5
        return s*seen[:,None,:]
def demos(split,n,seed):
    x,o,g=make(split,n,2,seed,'dense')
    return x[:,:,1],(o[:,:,1].T==x[:,1:2,1]).astype('int64')
