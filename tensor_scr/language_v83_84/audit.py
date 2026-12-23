import json,numpy as np
from pathlib import Path
d=json.load(open('longer.json'))
for k in ('8401','8402'):
    cos=np.array([r['cos'] for r in d[k]['trace']])
    print(k,'mean cosine',cos.mean(),'fraction >.90',np.mean(cos>.9))
data=json.load(open('data.json'))['test']
root=Path('scr8401/artifacts')
def load(k):return json.load(open(root/(k+'.json')))
native=load('native')
for s in ('8401','8402'):
    rows=load('trained'+s)
    p=np.array([r['ptr'] for r in rows])
    sets=np.sort(p,axis=2)
    print(s,'unchanged first:last',np.all(sets[:,0]==sets[:,-1],axis=1).sum(),'stable all', np.all(sets==sets[:,0:1],axis=(1,2)).sum())
    print('both endpoints ignoring third',sum(set(g['gold'][1:])<=set(q[0]) for q,g in zip(p,data)))
    print('distinct highest words',sum(len(set([(['<next>']+g['words'])[k] for k in step]))==3 for v,g in zip(p,data) for step in v))
    for k in ['trained'+s,'flat'+s,'swap'+s,'soft']:
        r=load(k)
        delta=np.array([np.mean(b['tf'])-np.mean(a['tf']) for a,b in zip(native,r)])
        print(k,'delta',delta.mean(),'ppl ratio',np.exp(delta.mean()),'post-first agreement',sum(np.sum(np.array(u['ids'][1:])==v['ids'][1:]) for u,v in zip(native,r))/672)
