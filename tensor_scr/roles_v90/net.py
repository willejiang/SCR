from back import *
L=32
class Codec(nn.Module):
    def __init__(self,k):
        super().__init__()
        self.k=k
        self.c=nn.Sequential(nn.Linear(D,128),nn.LayerNorm(128))
        self.lex=nn.Linear(128,D)
        self.ctx=nn.Linear(D,128)
        self.pos=nn.Parameter(torch.randn(L,128)*.1)
        self.enc=nn.TransformerEncoder(nn.TransformerEncoderLayer(128,4,256,dropout=0.,batch_first=True,norm_first=True),2,enable_nested_tensor=False)
        self.r=nn.Sequential(nn.LayerNorm(128),nn.Linear(128,96),nn.Tanh())
        self.syntax=nn.Linear(16,7);self.semantic=nn.Linear(32,10)
        self.pointer=nn.Linear(128,128)
        self.rel=nn.Linear(96,128)
        self.group=nn.Linear(128,128)
        self.dec=nn.Sequential(nn.Linear(224,128),nn.GELU(),nn.LayerNorm(128))
        self.addr=nn.Linear(128,128)
        self.cond=nn.Linear(96,128)
        self.read=nn.Sequential(nn.Linear(256,128),nn.GELU(),nn.Linear(128,10))
    def pair(self,a,f):
        q,k=f(a).chunk(2,-1)
        return q@k.transpose(-1,-2)/8
    def encode(self,h,w,valid,z):
        c=self.c(w)
        x=self.ctx(h)+c+self.pos
        # all arms obey identical segment causality
        allow=(z[:,None,:]<=z[:,:,None])&valid[:,None,:]
        t=self.enc(x,mask=(~allow).repeat_interleave(4,dim=0))
        r=self.r(t)
        s=self.pair(t,self.pointer)
        if self.k in 'EF':s=s+self.pair(r,self.rel)
        if self.k=='F':
            g=F.one_hot(z,4).float()*valid[:,:,None]
            pools=g.transpose(1,2)@t/g.sum(1).unsqueeze(-1).clamp_min(1)
            q=self.group(t)[:,:,:64];k=self.group(pools)[:,:,64:]
            # normalize conditional distribution inside each candidate Z
            local=s.masked_fill(~allow,-1e4)
            denom=(local.unsqueeze(-1).masked_fill(g[:,None]==0,-1e4)).logsumexp(2)
            s=local+(q@k.transpose(-1,-2)/8-denom)@g.transpose(1,2)
        p=s.masked_fill(~allow,-1e4).softmax(-1)
        return c,r,p
    def decode(self,c,r,p,valid):
        # No text, segment labels, absolute positions or encoder states here.
        u=self.dec(torch.cat([c,r],-1))
        score=self.pair(u,self.addr)+torch.log(p+1e-6)
        if self.k in 'EF':score=score+self.pair(r,self.cond)
        score=score.masked_fill(~valid[:,None,:],-1e4)
        context=score.softmax(-1)@u
        return self.read(torch.cat([u,context],-1)),score
    def loss(self,h,w,valid,z,sy,ro,head):
        c,r,p=self.encode(h,w,valid,z)
        a,b=self.decode(c,r,p,valid)
        mask=(ro>0)&valid
        lex=(1-F.cosine_similarity(self.lex(c),w,dim=-1))[valid].mean()
        loss=lex+F.cross_entropy(a[valid],ro[valid])+F.cross_entropy(b[mask],head[mask])
        if self.k in 'BDEF':
            loss=loss+.4*F.cross_entropy(self.syntax(r[:,:,:16])[valid],sy[valid])
        if self.k in 'CDEF':
            loss=loss+.4*F.cross_entropy(self.semantic(r[:,:,16:48])[valid],ro[valid])
        if self.k!='A':
            loss=loss+.4*F.nll_loss((p+1e-8).log()[mask],head[mask])
        hit=((a.argmax(-1)==ro)&(b.argmax(-1)==head))|~mask
        return loss,hit.all(1),lex
