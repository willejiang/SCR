from run import *
from bootstrap import selftest
def check():
    selftest()
    pairsets=[set(map(tuple,code_pairs(k))) for k in ('train','dev','test','novel')]
    assert sum(map(len,pairsets))==len(set.union(*pairsets))==300
    for style in ['training','mixed','dense','quiet','noise','repeat','reversal']:
        x,o,y=make('train',64,8,7481,style)
        for i,items in enumerate(x):
            tag={int(row[1]):int(row[0]) for row in items}
            mass={int(row[0]):int(row[2])+1 for row in items}
            pr=int(items[items[:,3]==1][0,0])
            assert len(tag)==2
            for j in range(9):
                if j:
                    kind,key,w=o[j-1,i]
                    if kind==2 and key in tag:
                        mass[tag[key]]=w+1
                a,b=mass[0],mass[1]
                act=4 if a+b<=3 else 2*pr+int(mass[pr]>3)
                assert y[j,i,4:].tolist()==[a-1,b-1,int(a<=3),int(b<=3),pr,act]
                for key,k in tag.items():
                    assert y[j,i,2*k]*5+y[j,i,2*k+1]==key
    x,o,y=pack(make('train',32,2,70010,'training'),'cpu')
    for a in ARMS:
        m=Net(a)
        for t in MODES:
            m.zero_grad()
            v=objective(m,(x,o,y),t)
            v.backward()
            assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in m.parameters())
            p,w=rollout(m,(x,o,y),t)
            alt,sw=rollout(m,(x.flip(1),o,None),t)
            assert p.shape==y.shape and torch.equal(p,alt)
            torch.testing.assert_close(w,sw.flip(-1))
        assert torch.equal(p,rollout(m,(x,o,torch.zeros_like(y)),t)[0])
        z,_=m.start(x)
        ref=reference(m,x,y)
        assert not ref.requires_grad
        torch.testing.assert_close(ref[0],z)
        for i in range(2):
            alt=x.clone()
            for j in range(len(x)):
                for row in range(2):
                    if o[i,j,0]==2 and x[j,row,1]==o[i,j,1]:
                        alt[j,row,2]=o[i,j,2]
            x=alt
            torch.testing.assert_close(ref[i+1],m.start(alt)[0])
        x,o,y=pack(make('train',32,2,70010,'training'),'cpu')
        u,_,w=m.advance(z,o[0],'dense')
        local,_,_=m.advance(z,o[0],'soft')
        glob,_,_=m.advance(z,o[0],'global')
        assert z.shape==(32,2,64)
        torch.testing.assert_close(local,z+w[:,:,None]*(u-z))
        torch.testing.assert_close(glob,z+w.mean(1)[:,None,None]*(u-z))
        print(a,sum(p.numel() for p in m.parameters()))
if __name__=='__main__':check()
