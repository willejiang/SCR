"""Independent recomputation of edit outcomes plus row sharing diagnostics."""
import numpy as np,json,sys
from pathlib import Path
from collections import Counter
rows=json.load(open('data.json'))['test'];root=Path(sys.argv[1])/'artifacts'
result=Path('RESULTS.md').read_text()
for arm in 'ABCD':
    merges=[]
    for seed in (9101,9102):
        name=arm+str(seed)
        with np.load(root/(name+'.npz')) as d:
            binary=d['merge'].astype(bool);merges.append(binary)
            assert np.all(binary==d['merge'])
            score=d['out']
            clean=lambda x:np.stack([x[...,0],np.where(x[...,0],x[...,1],-1)],-1)
            o=clean(score)
            for op in ['R','P']:
                ch=clean(d[op])
                bylang={'en':Counter(),'zh':Counter()}
                stats=Counter()
                for i,a in enumerate(rows):
                    if op not in a['edits']:continue
                    x,y=a['edits'][op];n=len(a['w'])
                    c=bylang[a['lang']];c['total']+=1
                    shared=abs(x-y)==1 and binary[i,min(x,y)]
                    c['alias']+=int(shared)
                    goal=np.array(list(zip(a['r'],a['h'])))
                    assert all(a['r'][t]>0 for t in (x,y)) and not np.array_equal(goal[x],goal[y])
                    if not np.array_equal(o[i,[x,y]],goal[[x,y]]):continue
                    c['elig']+=1
                    a0=o[i,:n].copy();a0[[x,y]]=a0[[y,x]]
                    ok=np.all(a0==ch[i,:n],axis=1)
                    c['target']+=int(ok[[x,y]].all())
                    c['other']+=int(not np.delete(ok,[x,y]).all())
                    c['clean']+=int(ok.all())
                    if shared:assert not ok.all()
                    touch=binary[i,:n]|np.roll(binary[i,:n],1)
                    status='same' if shared else 'touch' if touch[x] or touch[y] else 'single'
                    stats[status,'N']+=1;stats[status,'clean']+=int(ok.all())
                for lang,c in bylang.items():
                    prefix='|'+name+'|'+lang+'|'+op+'|'+'|'.join(str(c[k]) for k in ['total','alias','elig','target','other','clean'])+'|'
                    assert prefix in result,prefix
                print(name,op,*(f"{s} {stats[s,'clean']}/{stats[s,'N']}" for s in ['single','touch','same']))
            act=Counter();masks=np.zeros_like(binary)
            for i,a in enumerate(rows):
                if not a['complex']:continue
                n=len(a['w']);masks[i,:n-1]=True
                for j in np.flatnonzero(binary[i]):
                    assert j+1<n
                    act[(a['w'][j].lower(),a['w'][j+1].lower())]+=1
            print(name,'top',act.most_common(6),'complex sentences with merges',int(((binary&masks).sum(1)>0).sum()))
    a,b=merges
    print(arm,'Jaccard across seeds',(a&b&masks).sum(),(masks&(a|b)).sum())
