# Diagnostic only. Keep all 512 records and checkpoints, rescale both Q and K angles.
import net
from net import *
torch.set_num_threads(4)
original=net.rope
with torch.no_grad():
    t=batch(96,512,181512,test=True)
    for arm in 'BCD':
        for s in [8101,8102]:
            m=Net(arm).eval()
            m.load_state_dict(torch.load(f'scr8101/artifacts/{arm}{s}.pt',map_location='cpu',weights_only=True)['weights'])
            for ratio in (32, float('inf')):
                net.rope=lambda x,pos:original(x,pos/ratio)
                out=[]
                for j in range(0,96,8):
                    x,e,q,_,end,gold,_=Batch(*(v[j:j+8] for v in t))
                    z,y,a,r=m(x,e,q)
                    out.append(torch.stack([a.mean(1).argmax(-1)==gold,exact(y,end)],1))
                print(arm,s,ratio,torch.cat(out).view(32,3,2).sum(0).tolist(),flush=True)
net.rope=original
