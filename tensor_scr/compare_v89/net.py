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
        for i in range(24):
            p=f'model.layers.{i}.'
            def lin(z,k):return F.linear(z,w[p+k+'.weight'],w.get(p+k+'.bias'))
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
    def start(self,rows):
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
        h,cache=self.call(emb,pos,allow)
        features=(pool@h.float(),pool@emb.float(),pool.sum(2)>0)
        return h[:,-1].float(),features,(valid,pos[:,-1:]+1,cache,0)
    def step(self,z,state):
        valid,pos,cache,count=state
        n,m,_=z.shape
        mask=torch.zeros(n,1,valid.size(1)+count+m,device=z.device,dtype=self.dtype)
        mask[:,:,:valid.size(1)].masked_fill_(~valid[:,None],-torch.inf)
        mask[:,:,valid.size(1):]=-math.log(m)
        h,cache=self.call(z.to(self.dtype),pos.expand(-1,m),mask,cache)
        return h.float().mean(1),(valid,pos+1,cache,count+m)
    def soft(self,logits):
        # FP32 full vocabulary distribution, no index dispatched to feedback.
        return ((logits/.1).softmax(-1).to(self.dtype)@self.e).float()



    def block(self,x,cache,layout='B',state=None,queries=None,cut=False,bridge=None):
        # x is either the current 2-row content or a singleton last prompt token.
        # state/queries are scratch only. No data row can attend to scratch.
        valid,pos,kv,count=cache
        n,b,_=x.shape
        l=valid.size(1)+count
        dv=x.device
        pref=F.pad(valid,(0,count),value=True)
        ps=pos+torch.arange(b,device=dv)
        if layout=='A':ps=ps[:,-1:].expand(-1,b)
        parts=[x];positions=[ps]
        if state is not None:
            parts.append(state.expand(n,1,-1));positions.append(ps[:,-1:])
        if queries is not None:
            parts.append(queries);positions.append(ps[:,-1:]+torch.arange(4,device=dv))
        inp=torch.cat(parts,1).to(self.dtype);size=inp.size(1)
        mask=torch.zeros(n,size,l+size,dtype=torch.bool,device=dv)
        mask[:,:b,:l]=pref[:,None]
        mask[:,:b,l:l+b]=True
        if state is not None:
            mask[:,b,l+(b if cut else 0):l+b+1]=True
        if queries is not None:
            mask[:,-4:,:l]=pref[:,None]
            mask[:,-4:,l:l+b]=True
            # Q1 reads exactly the content's visible set, Q2 also sees both probes.
            mask[:,-3:,-4:]=torch.ones(4,4,dtype=torch.bool,device=dv).tril()[1:]
        h,full=self.call(inp,torch.cat(positions,1),mask,kv,bridge)
        keep=[tuple(y[:,:,:l+b].contiguous() for y in layer) for layer in full]
        return h.float(),(valid,pos+b,keep,count+b)
    def prepare(self,rows):
        # Caches up to but not including last token. Its processing is fused with Q1/Q2.
        h,_,(valid,pos,kv,_)=self.start([dict(ids=r['ids'][:-1]) for r in rows])
        x=self.e[torch.tensor([r['ids'][-1] for r in rows],device=h.device)]
        return x[:,None].float(),(valid,pos,kv,0)

def kl(logits,target):
    return F.kl_div(logits.log_softmax(-1),target.softmax(-1),reduction='none').sum(-1)
def cos(a,b):return F.cosine_similarity(a,b,dim=-1)
def small(a,b,dim=128):
    layer=nn.Sequential(nn.LayerNorm(a),nn.Linear(a,dim),nn.SiLU(),nn.Linear(dim,b))
    nn.init.zeros_(layer[-1].weight);nn.init.zeros_(layer[-1].bias)
    return layer



class Port(nn.Module):
    def __init__(self):
        super().__init__()
        self.read=small(D,D,256)
        self.write=small(D,D,256)
    def draft(self,z):return z+self.read(z)
    def inject(self,h,msg):
        rms=h.float().square().mean(-1,keepdim=True).add(1e-8).sqrt().detach()
        return h.float()+self.write(msg.float())*rms
    def diagnose(self,q,x,c,token,edit):
        bundle=[]
        def hook(i,h,norm):
            if i!=16:return h
            v=norm(h[:,-2]).float()
            a=self.draft(v)
            bundle.extend([v,a])
            if edit=='off':return h
            if edit=='raw':msg=((q.logits(v)/.3).softmax(-1).to(q.dtype)@q.e)
            elif edit=='pred':msg=((q.logits(a)/.3).softmax(-1).to(q.dtype)@q.e)
            else:msg=q.e[token if edit=='oracle' else token.roll(1)]
            return torch.cat([h[:,:-1],self.inject(h[:,-1:],msg[:,None]).to(h.dtype)],1)
        probes=torch.cat([x[:,-1:],x.new_zeros(len(x),3,D)],1)
        # probe row1 duplicates last input. row2 has its own position
        def wrapper(i,h,norm):
            if i!=16:return h
            return torch.cat([hook(i,h[:,:-2],norm),h[:,-2:]],1)
        h,_=q.block(x,c,queries=probes,bridge=wrapper)
        return torch.stack(bundle+[h[:,-3]],1)

class Think(nn.Module):
    def __init__(self,arm,port):
        super().__init__()
        self.arm=arm
        self.port=port
        self.queries=nn.Parameter(torch.cat([torch.zeros(1,D),torch.randn(3,D)*.016]))
        self.delta=small(5*D,4*D,192)
        self.r=nn.Linear(D,16);self.ptr=nn.Linear(16,4)
        self.gate=nn.Linear(16,1)
        self.plan=nn.Sequential(nn.LayerNorm(D),nn.Linear(D,192),nn.SiLU(),nn.Linear(192,D))
        self.condition=small(D,4*D,96)
        self.down=nn.Sequential(nn.LayerNorm(D),nn.Linear(D,128))
        self.slot=nn.Parameter(torch.randn(4,128)*.12)
        self.attn=nn.MultiheadAttention(128,4,batch_first=True)
        self.cross=nn.MultiheadAttention(128,4,batch_first=True)
        self.ff=nn.Sequential(nn.LayerNorm(128),nn.Linear(128,256),nn.SiLU(),nn.Linear(256,128))
        self.up=nn.Sequential(nn.LayerNorm(128),nn.Linear(128,D))
        self.use=small(D,D,128)
    def emit(self,q,x,c,edit='normal'):
        probes=torch.cat([x[:,-1:],x.new_zeros(len(x),3,D)],1)+self.queries
        plans=[]
        def hook(i,y,norm):
            if i==12 and self.arm=='A':
                z=self.plan(y[:,-5].float())
                plans.append(z)
                if edit=='swap':z=z.roll(1,0)
                if edit=='fact':z=z.reshape(-1,2,D).flip(1).reshape(-1,D)
                if edit=='para':z=z.reshape(-1,2,2,D).flip(1).reshape(-1,D)
                if edit=='offplan':return y
                if edit=='blank':z=z*0
                h=y[:,-4:].float()
                scale=h.square().mean(-1,keepdim=True).add(1e-8).sqrt().detach()
                g=self.condition(z).reshape(-1,4,D).tanh()
                return torch.cat([y[:,:-4],(h+.5*scale*g).to(y.dtype)],1)
            if i in (12,18) and self.arm!='A':
                h=y[:,-4:].float()
                mem=self.down(y[:,:-4].float())
                if self.arm in 'BD':
                    prev=y[:,-5:-4].float().expand_as(h) if i==12 else plans[-1]
                else:
                    prev=h
                a=self.down(prev)+self.slot
                a=a+self.attn(a,a,a,need_weights=False)[0]
                a=a+self.cross(a,mem,mem,need_weights=False)[0]
                z=self.up(a+self.ff(a))
                if i==12:plans.append(z)
                if edit=='swap':z=z.roll(1,0)
                if edit=='flip':z=z.flip(1)
                if edit=='fact':z=z.reshape(-1,2,4,D).flip(1).reshape(-1,4,D)
                if edit=='para':z=z.reshape(-1,2,2,4,D).flip(1).reshape(-1,4,D)
                if edit=='blank':z=z*0
                if edit=='offplan':return y
                scale=h.square().mean(-1,keepdim=True).add(1e-8).sqrt().detach()
                return torch.cat([y[:,:-4],(h+.5*scale*self.use(z).tanh()).to(y.dtype)],1)
            if i==16 and edit!='cut':
                pred=self.port.draft(norm(y[:,-4:-1]).float())
                msg=((q.logits(pred)/.3).softmax(-1).to(q.dtype)@q.e)
                if edit=='donor':msg=msg.roll(1,0)
                return torch.cat([y[:,:-3],self.port.inject(y[:,-3:],msg).to(y.dtype)],1)
            return y
        h,cache=q.block(x,c,queries=probes,bridge=hook)
        anchor=h[:,-5]
        a=h[:,-4:]
        v=torch.cat([(anchor+.15*(a[:,0]-anchor))[:,None],a[:,1:]],1)
        raw=v+self.delta(h[:,-5:].flatten(1)).view(-1,4,D)
        r=self.r(F.layer_norm(raw,(D,))).tanh()
        p=self.ptr(r).softmax(-1)
        u=raw+.12*self.gate(r).sigmoid()*(p@raw-raw)
        return u,p,plans[0] if plans else anchor*0,cache
    def roll(self,q,x,c,n,edit='normal'):
        seq=[]
        for j in range(n):
            u,p,d,c=self.emit(q,x,c,edit)
            s=q.logits(u)
            x=((s/.2).softmax(-1).to(q.dtype)@q.e).float()
            seq.append((s,x,p,u,d))
            if edit=='repeat':x=x[:,:1].expand_as(x)
        return seq

def joint(s,ids):
    # rank the true ordered tuple above in-batch blocks and shifted endings
    cand=torch.stack([ids,ids.roll(1,0),ids.roll(1,1),torch.cat([ids[:,:1],ids.roll(1,0)[:,1:]],1),ids[:,:1].expand_as(ids)],2)
    scores=s.gather(2,cand).mean(1)
    valid=(cand!=ids[:,:,None]).any(1)
    valid[:,0]=True
    return F.cross_entropy(scores.masked_fill(~valid,-torch.inf),torch.zeros(len(ids),device=s.device,dtype=torch.long))
