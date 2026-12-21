"""Bounded token-history control. No learned recurrent state."""
from train import *
def window_predict(scores):return torch.stack([t.argmax(-1) for t in scores],-1)
class Window(nn.Module):
    def __init__(self):
        super().__init__()
        self.emb=nn.Embedding(64,48)
        self.pos=nn.Parameter(torch.randn(46,48)*.1)
        self.layers=nn.TransformerEncoder(nn.TransformerEncoderLayer(48,4,128,0.,batch_first=True,norm_first=True),3,enable_nested_tensor=False)
        self.head=mlp(48,128,sum(WIDTHS))
        self.register_buffer('causal',torch.ones(46,46,dtype=torch.bool).triu(1))
    def forward(self,x,o):
        # two rows of color, digit, digit, mass, priority. 8 prior + 1 current packet would be 46 tokens.
        c,t,w,p=x.unbind(-1)
        start=torch.stack([c,2+t//5,7+t%5,12+w,18+p],-1).flatten(1)
        k,t,w=o.unbind(-1)
        rows=torch.stack([20+k,2+t//5,7+t%5,12+w],-1)
        rows[:,:,1:]=torch.where((k==2)[:,:,None],rows[:,:,1:],23)
        seq=torch.cat([start,rows.transpose(0,1).flatten(1)],1)
        n=seq.shape[1]
        h=self.layers(self.emb(seq)+self.pos[:n],mask=self.causal[:n,:n],is_causal=True)
        return self.head(h[:,9::4]).split(WIDTHS,-1)
def fitwindow(s,smoke):
    torch.manual_seed(s); gen=torch.Generator().manual_seed(s)
    m=Window().cuda()
    opt=torch.optim.AdamW(m.parameters(),lr=.0015,fused=True)
    b=pack(batch('cont',8 if smoke else 16384,9,73033 if smoke else s*71),'cuda')
    x,o,g=b
    steps=600 if smoke else 1800
    file=out/f'window{s}.pt'
    start=time.monotonic();first=0
    if not smoke and file.exists():
        ck=torch.load(file,map_location='cpu',weights_only=True)
        m.load_state_dict(ck['weights']);opt.load_state_dict(ck['opt'])
        torch.set_rng_state(ck['cpu']);torch.cuda.set_rng_state(ck['gpu']);gen.set_state(ck['rng']);first=ck['step']
    for i in range(first+1,steps+1):
        if not smoke and i==1450:opt.param_groups[0]['lr']=.00035
        j=torch.arange(8,device='cuda') if smoke else torch.randint(len(x),(128,),generator=gen).cuda()
        h=m(x[j],o[:,j])
        v=loss([t.flatten(0,1) for t in h],g[:,j].transpose(0,1).flatten(0,1))
        opt.zero_grad(set_to_none=True);v.backward()
        norm=torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        if i==1:assert torch.isfinite(norm) and norm>0
        opt.step()
        if smoke and i%25==0:
            with torch.no_grad():
                pred=window_predict(m(x,o)).transpose(0,1)
                if (pred==g).all():print('pass window',i,8);return
        if not smoke and i%300==0:
            assert torch.isfinite(v)
            torch.save(dict(weights=m.state_dict(),step=i,opt=opt.state_dict(),rng=gen.get_state(),cpu=torch.get_rng_state(),gpu=torch.cuda.get_rng_state()),file.with_suffix('.tmp'))
            os.replace(file.with_suffix('.tmp'),file)
            print('window',s,i,float(v.detach()),time.monotonic()-start,sum(p.numel() for p in m.parameters()))
    if smoke:raise RuntimeError('window smoke')
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    fitwindow(7001,True)
    for s in seeds:fitwindow(s,False)

