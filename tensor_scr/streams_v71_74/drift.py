from evaluate import *
def investigate(s,style):
    x,o,g=pack(make('test',256,512,741031,style),'cpu')
    m=load('v70',s)
    z=m.start(x)[0];origin=z.clone()
    alive=(predict(m.readout(z))==g[0]).all(1)
    rows=[];first=[]
    for t,pkt in enumerate(o):
        zz,w=m.step(z,pkt,[]);w=w[:,:,0]
        target=(x[:,:,1]==pkt[:,1,None])
        assert (target.sum(1)==1).all()
        good=(predict(m.readout(zz))==g[t+1])
        firstbad=alive&~good.all(1)
        route=w[target]>w[~target]
        delta=(zz-z).norm(dim=2)
        badid=~good[:,:4].all(1)
        first.append([int(k.sum()) for k in (firstbad,firstbad&route,firstbad&badid,firstbad&route&badid)])
        if t+1 in [1,8,32,64,128,256,512]:
            rows.append([t+1]+[float(k.float().mean()) for k in (route,w[target],w[~target],delta[target],delta[~target],(zz[:,:,:32]-origin[:,:,:32]).norm(dim=-1),(zz[:,:,32:48]-origin[:,:,32:48]).norm(dim=-1),(zz[:,:,48:]-origin[:,:,48:]).norm(dim=-1))])
        alive&=good.all(1);z=zz
    return dict(first=np.sum(first,0).tolist(),stats=rows)
tests()
print('checks passed')
Path('drift.json').write_text(json.dumps({str(s)+style:investigate(s,style) for s in seeds for style in ['repeat','dense']}))
