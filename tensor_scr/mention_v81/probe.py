# Post-hoc causal removal of the +10 entity prior. Keep contextual K and query unchanged.
from net import *
torch.set_num_threads(4)
with torch.no_grad():
    for arm in 'ABCD':
        for s in [8101,8102]:
            m=Net(arm).eval()
            m.load_state_dict(torch.load(f'scr8101/artifacts/{arm}{s}.pt',map_location='cpu',weights_only=True)['weights'])
            for l in [8,512]:
                t=batch(96,l,181000+l,test=True)
                res=[]
                for j in range(0,96,8):
                    x,e,q,_,end,gold,_=Batch(*(v[j:j+8] for v in t))
                    h=m.encode(x)[0]
                    z,y,a,r=m(x,e,q,encoded=h)
                    xp=x.clone();xp[...,49:]=0
                    _,yp,ap,_=m(xp,e,q,z=z,encoded=h)
                    p=ap.mean(1).argmax(1)
                    out=[p==gold,p//4==gold//4,exact(yp,end)]
                    if arm=='B':
                        for head in a.unbind(1):
                            val=m(x,e,q,z=z,override=head,encoded=h)[1]
                            out.extend([head.argmax(1)==gold,exact(val,end)])
                    res.append(torch.stack(out,1))
                print(arm,s,l,torch.cat(res).sum(0).tolist(),flush=True)
