from pathlib import Path
import sys,json,torch
import numpy as np
p=Path(sys.argv[1])/'artifacts'
rows=json.load(open('data.json'))['test']
a={f.stem:dict(np.load(f)) for f in p.glob('[ABCDE]*.npz')}
ref=a['A8901']['ref'].reshape(192,3,4)
def weigh(groups):
    idx=np.unique(groups,return_inverse=True)[1]
    n=idx.max()+1
    counts=rng.multinomial(n,np.full(n,1/n),size=5000)[:,idx]
    return counts/counts.sum(1,keepdims=True)
rng=np.random.default_rng(89011)
w=np.concatenate([weigh([r['sid'].rsplit('-',1)[0] for r in rows[:96]]),weigh([int(r['sid'].split('-s')[-1])//40 for r in rows[96:]])],1)/2
def interval(v):return np.round([v.mean(),*np.percentile(w@v,[2.5,97.5])],4)
def stats(n):
    v=a[n]
    y=v['ids']
    i,j=np.triu_indices(4,k=1)
    matches=(y==ref).mean(2)
    return np.stack([matches[:,1:].mean(1),(y[:,:,i]==y[:,:,j]).mean((1,2)),v['kl'][:,1:].mean((1,2)),matches[:,0],(y==ref).all(2).mean(1)],1)
for s in ['8901','8902']:
    for x,y in ['CB','ED']:
        print(x+'-'+y,s,'post hits, repeated pairs, post KL, first matches, full blocks')
        for v in (stats(x+s)-stats(y+s)).T:print(interval(v))
    for k in 'ABCDE':
        n=k+s
        y=a[n]['ids']
        print(n,'hit per block',np.round((y==ref).mean((0,2)),4),'distinct',round(np.apply_along_axis(lambda z:len(set(z)),2,y).mean(),3))
from net import Think,Port
for arm in 'ABCDE':
    m=Think(arm,Port())
    ck=torch.load(p/(arm+'8901.pt'),map_location='cpu',weights_only=True)
    assert ck['step']==120
    m.load_state_dict(ck['model'])
    print(arm,'parameters with optimizer state',sum(v['exp_avg'].numel() for v in ck['opt']['state'].values()))
    if arm=='A':continue
    for s in ['8901','8902']:
        v=a[arm+s]
        print(arm+s,'flipped vs normal per position',(v['flip'][:,0]!=v['ids'][:,0]).sum(0),'off vs normal',(v['offplan'][:,0]!=v['ids'][:,0]).sum(0))
