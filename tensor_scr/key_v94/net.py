from back import *
L=32
class Codec(nn.Module):
    def __init__(self,k):
        super().__init__()
        self.k="F";self.arm=k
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
    # Shared ordered lexical decoder plus exact legacy mean-head diagnostic
        self.order=nn.Linear(128,12*128)
        if k[0]=='B':
            self.score=nn.Linear(896,4)
            self.bias=nn.Parameter(torch.randn(12,4)*.4)
            self.reduce=nn.Linear(896,32)
        if k[0]=='C':
            self.reduce=nn.Linear(896,128)
            self.position=nn.Parameter(torch.randn(12,128)*.35)
            self.layer=nn.TransformerEncoderLayer(128,4,256,0.,batch_first=True,norm_first=True)
        if k[0]=='D':
            self.reduce=nn.Linear(896,32)
            self.combine=nn.Linear(96,32)
    def content(self,w):
        if self.arm[0]=='A':return self.c(self.mean[w])
        ids=self.ids[w]
        mask=ids!=0
        x=self.emb[ids]
        k=self.arm[0]
        if k=='B':
            att=(self.score(x)+self.bias).masked_fill(~mask.unsqueeze(-1),-1e4).softmax(-2)
            a=(att.transpose(-1,-2)@self.reduce(x)).flatten(-2)
        if k=='C':
            t=(self.reduce(x)+self.position).reshape(-1,12,128)
            a=self.layer(t,src_key_padding_mask=~mask.view(-1,12))[:,0].reshape(*w.shape,128)
        if k=='D':
            t=self.reduce(x)*mask.unsqueeze(-1)
            a=self.combine(t.reshape(*w.shape,3,4,32).transpose(-2,-3).flatten(-2)).flatten(-2)
        return self.c[1](a)
    def pair(self,a,f):
        q,k=f(a).chunk(2,-1)
        return q@k.transpose(-1,-2)/8
    def encode(self,h,w,valid,z):
        c=self.content(w)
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
        ix=w[valid]; cc=c[valid]
        old=(1-F.cosine_similarity(self.lex(cc),self.mean[ix],dim=-1)).mean()
        pred=F.normalize(self.order(cc),dim=-1)
        lex=(1-(pred*self.targets[ix]).sum(-1)).mean()
        aux=0
        if self.arm[1]=='1':
            unique,labels=ix.unique(return_inverse=True)
            aux=.3*F.cross_entropy((pred@self.targets[unique].T)/.06,labels)
        loss=lex+old+aux+F.cross_entropy(a[valid],ro[valid])+F.cross_entropy(b[mask],head[mask])
        if self.k in 'BDEF':
            loss=loss+.4*F.cross_entropy(self.syntax(r[:,:,:16])[valid],sy[valid])
        if self.k in 'CDEF':
            loss=loss+.4*F.cross_entropy(self.semantic(r[:,:,16:48])[valid],ro[valid])
        if self.k!='A':
            loss=loss+.4*F.nll_loss((p+1e-8).log()[mask],head[mask])
        hit=((a.argmax(-1)==ro)&(b.argmax(-1)==head))|~mask
        return loss,hit.all(1),lex
