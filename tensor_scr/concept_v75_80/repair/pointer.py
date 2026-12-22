from core import *
class Pointer(Model):
    def __init__(self,a):
        super().__init__(a)
        self.slot=nn.Linear(96,24)
        self.source=nn.Linear(48,24)
        self.empty=nn.Linear(96,1)
        self.create=nn.Linear(96,1)
    def kv(self,z):
        keys=self.k(F.pad(z[...,:48],(0,16)))
        return keys,self.val(F.pad(z[...,:48],(0,16))),z[...,49:],1-z[...,:1]
    def forward(self,last,cache=None):
        entry=self.kv(last)
        mem=entry if cache is None else tuple(torch.cat([a,b],1) for a,b in zip(cache,entry))
        k,v,p,valid=mem
        content=F.pad(last[...,:48],(0,16))
        pooled=content.sum(1)
        logit=(self.q(pooled)[:,None]*k).sum(-1)/math.sqrt(32)
        if self.arm!='nop':logit=logit+10*(last[:,:,49:].sum(1)[:,None]*p).sum(-1)
        at=(logit+valid.squeeze(-1).clamp_min(1e-12).log()).softmax(1)
        ctx=(at[:,:,None]*v).sum(1)
        h=self.mix(torch.cat([self.local(content).sum(1),ctx],1))
        u=h[:,None]+self.query
        l=self.out(u)
        if self.arm in ('copy','nop','multiP'):
            q=self.slot(u);key=self.source(last[...,:48])
            score=(q@key.transpose(1,2))/5
            w=torch.cat([score,self.empty(u),self.create(u)],-1).softmax(-1)
            pf=w[:,:,:4]@last[...,48:]+F.pad(w[:,:,4:5],(0,15))+w[:,:,5:]*l[...,48:].softmax(-1)
            l=torch.cat([l[...,:48],pf.clamp_min(1e-12).log()],-1)
        return torch.cat([q.softmax(-1) for q in fields(l)],-1),self.stop(h)[:,0],mem,l,at
