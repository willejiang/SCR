import numpy as np,json
from pathlib import Path
from collections import defaultdict,Counter
def load(f):return json.load(open(f,encoding='utf-8-sig'))
key=load('key.json')
scores=defaultdict(list)
for f in range(4):
    for i,*x in load(f'judge{f}.txt'):
        if i==0:x=list(load('judge0keys.txt').values())
        if len(x)==1:x=x[0]
        assert len(x)==5 and all(k in range(3) for k in x)
        for model,val in zip(key[str(i)],x):scores[model].append(val)
for name,v in scores.items():print(name,'blind 0/1/2',*[v.count(k) for k in range(3)],'exclude first',v[1:].count(2))
p=Path('scr8501/artifacts')
for k in (2,4):
    for s in (8501,8502):
        v=np.load(p/f'normal{s}k{k}.npz')
        for name in ['ids','ref']:
            a=v[name].reshape(256,12)
            print(k,s,name,'consecutive repeat',round((a[:,1:]==a[:,:-1]).mean(),4),'eos',np.isin(a,[151643,151645]).any(1).sum())
        print('rows all same',np.mean((v['rows']==v['rows'][:,:,:1]).all(-1)),'next hits',v['next'].sum(),'first hit',v['next'][:,0].sum(),'first-block per-offset hits',(v['ids'][:,0]==v['ref'][:,0]).sum(0))
        print('first block decoded additional hits by count',Counter((v['ids'][:,0,1:]==v['ref'][:,0,1:]).sum(1).tolist()))
