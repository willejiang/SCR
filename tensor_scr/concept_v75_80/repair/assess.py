from go import *
import json
torch.set_num_threads(2)
torch.set_grad_enabled(False)
folder=Path('scr8003/artifacts')
def load(a,s):
    m=Repair(a)
    ck=torch.load(folder/f'{a}{s}.pt',map_location='cpu',weights_only=True)
    assert ck['step']==400
    m.load_state_dict(ck['weights'])
    return m.eval()
def corpus(m,lang):
    t=torch.tensor(ud[lang])
    mask,eq,v=checks(m,t)
    return [int(mask.sum()),int((eq[...,:2].all(-1)&mask).sum()),*[int((eq[...,j]&mask).sum()) for j in (2,3,4)],int(v.all(-1).sum()),int(sscore(m,t[None]).sum())]
def block(y):
    q=y.clone()
    q[1,:,:,0][q[1,:,:,1]==3]=15
    q[2,:,:,0][q[2,:,:,1]==6]=20
    addr=q[1,:,:,2].sum(-1)
    a=(q[0,:,:,0]*(q[0,:,:,2]==addr[:,None])).sum(1)
    q[3,:,:,0][q[3,:,:,1]==8]=a
    return q
def event(m,y):
    x=code(y);n=len(x[0]);yg=block(y);correction=code(yg[1]);junk=code(noise(n,np.random.default_rng(80553)))
    z,t,c,*_=m(x[1],m.prefix([x[0]]))
    final,b,cc,*_=m(z,c)
    def ok(z,y,t,stop):
        return exact(read(z),y)&((t>0)==stop)
    one=ok(z,y[2],t,False);good=one&ok(final,y[3],b,True)
    stats={'one':int(one.sum()),'both':int(good.sum())}
    # Insert a physical observation as next committed block, no pending query saved.
    for num in [1,2,4,8]:
        h=[x[0],x[1],z]+[junk]*(num-1)
        after,flag,*_=m(junk,m.prefix(h))
        stats['junk'+str(num)]=int((one&ok(after,y[3],flag,True)).sum())
    for name,h in [('before',[x[0],x[1]]),('mid',[x[0],x[1],z]),('after',[x[0],x[1],z,final])]:
        zc,t,cache,*_=m(correction,m.prefix(h))
        end,b,*_=m(zc,cache)
        changed=y[2,:,:,0].eq(20).sum(1)==0
        solved=ok(zc,yg[2],t,False)&ok(end,yg[3],b,True)
        stats[name]=[int(solved.sum()),int((changed&good).sum()),int((solved&changed&good).sum())]
    test=m(z,m.prefix([x[0],x[1]]))
    torch.testing.assert_close(test[0],final,atol=1e-5,rtol=1e-4)
    return stats
def stress(m,y,seed):
    # A sequence of re-reports of the same event. A revision supersedes earlier reports.
    x=code(y);yc=block(y);changed=code(yc[1]);n=len(x[0])
    rng=np.random.default_rng(seed)
    h=[x[0]];out={};paths=torch.ones(n,dtype=torch.bool)
    junk=code(noise(n,rng))
    for i in range(1,513):
        isblock=torch.tensor(rng.random(n)<.5)
        e=torch.where(isblock[:,None,None],changed,x[1])
        def run(history):
            z,t,c,*_=m(e,m.prefix(history))
            p,b,_,*_=m(z,c)
            good=(t<0)&(b>0)
            for j,pred in [(2,z),(3,p)]:
                good=good&exact(read(pred),torch.where(isblock[:,None,None],yc[j],y[j]))
            return z,p,good
        z,p,ok=run(h);paths&=ok
        if i%32==0:
            out[i]=[int(ok.sum()),int(paths.sum()),int(run(h[-7:])[2].sum()),int(run([h[0]]+h[-6:])[2].sum()),int(run(h[-1:])[2].sum())]
        # Append the model's own predictions; two calls are scored even when stop is wrong.
        h.extend([e,z,p])
    return out
def longprefix(m,y):
    x=code(y);junk=code(noise(len(x[0]),np.random.default_rng(80554)))
    stats={}
    for t in [256,512]:
        def run(h):
            z,s,c,*_=m(x[1],m.prefix(h))
            p,b,*_=m(z,c)
            return int((exact(read(z),y[2])&exact(read(p),y[3])&(s<0)&(b>0)).sum())
        stats[t]=[run([x[0]]+[junk]*t),run([junk]*7),run([x[0]]+[junk]*6)]
    return stats
if __name__=='__main__':
    result={}
    for a in ['full']:
        for s in [7701,7702]:
            if not (folder/f'{a}{s}.pt').exists():continue
            m=load(a,s)
            if a in ['full','token']:
                r={split:event(m,data(256,80553,split)) for split in ['test','novel']}
                r['fresh']=event(m,data(256,80677,'test'));r['prefix']=longprefix(m,data(256,80553,'test'))
                if a=='full':r['stress']=stress(m,data(16,80553,'test'),80660)
            else:r={lang:corpus(m,lang) for lang in ['en','zh']}
            result[a+str(s)]=r;print(a,s,r.get('prefix',r.get('en')),flush=True)
            Path('results.json').write_text(json.dumps(result))
