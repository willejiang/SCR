from evaluate import *
raw=[]
for style in ['noise','alternating']:
    x,o,g=make('test',256,512,741031,'noise')
    if style=='alternating':
        _,d,_=make('test',256,512,741031,'dense')
        o[::2]=d[::2]
        tag=g[0,:,:4:2]*5+g[0,:,1:4:2]
        wt=g[0,:,4:6]+1
        for t,pkt in enumerate(o):
            hit=pkt[:,1,None]==tag
            assert (hit.sum(1)==(t%2==0)).all()
            wt=np.where(hit,pkt[:,2,None]+1,wt)
            g[t+1]=truth(tag,wt,g[0,:,8])
    for a in ['v70','local','combo','joint','split']:
        for s in seeds:
            m=load(a,s)
            p,w=play(m,torch.tensor(x),torch.tensor(o))
            raw.append(dict(a=a,s=s,style=style,**score(p,g,o)))
Path('noise.json').write_text(json.dumps(raw))
for a in ['v70','local','combo','joint','split']:
    print(a,[[sum(q[k] for q in raw if q['a']==a and q['style']==style) for k in ['final','path']] for style in ['noise','alternating']])
