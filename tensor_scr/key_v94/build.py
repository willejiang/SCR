from pathlib import Path
s=Path('../grain_v93/go.py').read_text()
s=s.replace('self.k=k','self.k=k;self.separate=k[0] in "BD";self.member=k[0] in "CD"')
s=s.replace("        if self.k=='A':hard=hard&False\n","").replace("if self.k=='D' and self.training:",'if self.training:')
s=s[:s.index('        # Only starts')]+'''        def join(a):return torch.cat([a,starts*nxt(a)],-1)
        z=self.pack(join(c))*on
        z=torch.cat([z[:,:,:128],z[:,:,128:256]*starts,z[:,:,256:]*starts*(not self.member)],-1)
        features=join(t)
        if self.member:
            # each member owns a header, partner visible symmetrically
            features=features+torch.cat([torch.zeros_like(t),prev(starts)*prev(t)],-1)
        rp=self.rel(features)*(tail(v.float()) if self.member else on)
        return (z,rp[:,:,:64],rp[:,:,64:],m,v),score,allowed
    def decode(self,z,r,p,m,v):
        s=tail(m)
        def expand(x):
            a,b=x.chunk(2,-1)
            return a+prev(s*b)
        c=expand(self.unpack(z))
        def read(x):
            return x.chunk(2,-1)[0] if self.member else expand(x)
        role,key=r,r
        if self.separate:
            role=F.pad(r[:,:,:32],(0,32))*math.sqrt(2)
            key=F.pad(r[:,:,32:],(32,0))*math.sqrt(2)
        a=read(self.roles(role))
        key=read(self.keys(key));query=read(self.queries(p))
        ptr=(query@key.transpose(1,2))/4
        return a,ptr.masked_fill(~v[:,None,:],-1e4),c
    def edit(self,u,op,targets):
        z,r,p,m,v=u
        addr=targets.clamp_min(0)
        if not self.member:addr=addr-prev(m).long().gather(1,addr)
        order=torch.arange(M,device=m.device).expand(len(m),M).clone()
        order.scatter_(1,addr,addr.flip(1))
        def exch(x):return x.gather(1,order.unsqueeze(-1).expand_as(x))
        if op=='P':p=exch(p)
        else:r=torch.cat([exch(r)[:,:,:32],r[:,:,32:]],-1) if self.separate else exch(r)
        return z,r,p,m,v
    def objective(self,u,op,targets,r,p):
        a,b,_=self.decode(*self.edit(u,op,targets))
        valid=u[-1]&(targets[:,0,None]>=0)
        ix=targets.clamp_min(0)
        select=torch.zeros_like(valid).scatter_(1,ix,True)&valid
        def swap(x):return x.scatter(1,ix,x.gather(1,ix.flip(1)))
        ra=swap(r) if op=='R' else r
        pa=swap(p) if op=='P' else p
        def ce(pred,gold):
            return F.cross_entropy(pred.transpose(1,2),gold,reduction='none')
        val=ce(a,ra)+(ra>0)*ce(b,pa)
        rest=valid&~select
        return (val*select).sum()/select.sum().clamp_min(1)+.25*(val*rest).sum()/rest.sum().clamp_min(1)
    def step(self,h,c,v,r,p,rt,pt):
        u,score,allow=self.encode(h,c,v)
        a,ptr,x=self.decode(*u);m=u[3]
        mask=v&(r>0)
        base=F.cross_entropy(a[v],r[v])+F.cross_entropy(ptr[mask],p[mask])
        rec=(1-F.cosine_similarity(x,c,dim=-1))[v].mean()+.1*F.mse_loss(x[v],c[v])
        loss=base+2*rec+10*((m.sum(1)/v.sum(1)-.18)**2).mean()
        if self.k[1]=='1':
            loss=loss+.25*(self.objective(u,'R',rt,r,p)+self.objective(u,'P',pt,r,p))
'''+s[s.index('        exact='):]
s=s.replace("tag('B'),tag('C')","tag('R')[:,:2],tag('P')[:,:2]")
s=s[:s.index("    result['noR']")]+'''    for op,targets in zip('RP',data[-2:]):
        result[op]=read(m.edit(u,op,targets))[0]
    result['split']=read(m.encode(h,c,v,torch.zeros_like(v))[0])[0]
'''+s[s.index('    return {k:a.cpu'):]
s=s.replace("for k in 'ABCD'","for k in [i+j for i in 'ABCD' for j in '01']")
s=s.replace("if k!='A':assert","assert").replace('else 1600','else 1200')
Path('go.py').write_text(s)
