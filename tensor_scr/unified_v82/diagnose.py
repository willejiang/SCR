from net import *
from collections import Counter
torch.set_num_threads(5)
@torch.no_grad()
def check(m,l):
    t=batch(96,l,282000+l,test=True)
    ii=0 if l==8 else 2
    x,e,q,_,end,addr,_=t
    x,e,q,addr=x[ii::3],e[ii::3],q[ii::3],addr[ii::3]
    if l==8:
        q2=q.clone();q2[:,:32]=torch.tensor(tags[t.info[::3][np.arange(32),5+(t.info[::3,1]+1)%8]])
        z,y,a,_=m(x,e,q);z2,y2,a2,_=m(x,e,q2)
        p=a.mean(1);p2=a2.mean(1)
        print('tag',int((p.argmax(1)!=p2.argmax(1)).sum()),int((~exact(y,y2)).sum()),float((p-p2).abs().sum(-1).mean()/2))
        return
    hits={k:[] for k in [-1,0,1,10]}
    for j in range(0,32,4):
        u=slice(j,j+4)
        z,_,_,cache=m.step(m.prefix(x[u],e[u],q[u]))
        for shift in hits:
            w=m.step(z[:,None],cache,shift=shift)[2].mean(1)
            hits[shift].extend((1+w.argmax(1)//4).tolist())
    for shift,h in hits.items():print(shift,Counter(h).most_common(3),sum(v==r+shift for v,r in zip(h,hits[0])))
for a in 'BC':
    for s in (8201,8202):
        print(a,s)
        m=Net(a).eval()
        m.load_state_dict(torch.load(f'scr8201/artifacts/{a}{s}.pt',map_location='cpu',weights_only=True)['weights'])
        check(m,8);check(m,512)
