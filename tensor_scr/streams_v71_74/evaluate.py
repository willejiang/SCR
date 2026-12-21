from train import *
import json,sys
torch.set_num_threads(1)
torch.set_grad_enabled(False)
root=Path(sys.argv[1] if len(sys.argv)>1 else 'scr717401')
def load(a,s):
    m=init('cont' if a=='v70' else a,s,'cpu')
    if a!='v70':
        f=root/'artifacts'/f'{a}{s}.pt'
        ck=torch.load(f,map_location='cpu',weights_only=True)
        assert ck['step']==(1200 if a in ('joint','split') else 300)
        m.load_state_dict(ck['weights'])
    return m.eval()
def score(p,g,o):
    eq=(p==g);full=eq.all(-1);chg=g[1:,:,4:6]!=g[:-1,:,4:6]
    valid=chg.sum(-1)==1
    new=(eq[1:,:,4:6]|~chg).all(-1)
    old=(eq[1:,:,4:6]|chg).all(-1)
    eligible=(eq[:-1,:,4:6]|chg).all(-1)&valid
    joint=new&old&eq[1:,:,:4].all(-1)&eq[1:,:,8]
    repeat=(o[:,:,0]==2)&~chg.any(-1)&full[:-1]
    first=(~full).argmax(0)
    ids=eq[:,:,:4].all(-1)
    invented=~(p[-1,:,:4].reshape(-1,2,1,2)==g[-1,:,:4].reshape(-1,1,2,2)).all(-1).any(-1).all(-1)
    stats=dict(n=full[0].size,start=full[0],one=full[1],two=full[2],final=full[-1],action=eq[-1,:,9],path=full.all(0),changed=valid,new=valid&new,old=valid&old,keep_den=eligible,keep=eligible&old,joint=valid&joint,repeat_den=repeat,bad=repeat&~full[1:],firstid=~ids[first,np.arange(len(first))],invented=invented,ids=ids[-1])
    return {k:int(np.sum(v)) for k,v in stats.items()}
def tests():
    x,o,g=batch('joint',32,512,741031,'test','dense')
    assert (o[::128,:,0]==3).all()
    assert (g[1::128,:,:2]==g[:-1:128,:,2:4]).all()
    assert (g[1::128,:,4:]==g[:-1:128,:,4:]).all()
    assert score(g,g,o)['path']==32
    x,o,g=make('test',32,512,741031,'repeat')
    assert (g==g[0]).all()
    p=g.copy();p[1,1,0]=8
    r=score(p,g,o)
    assert r['firstid']==r['bad']==1 and r['path']==31 and r['final']==32
    x,o,g=make('test',32,2,1,'dense')
    g[1:]=g[0];g[1:,0,4]+=1;p=g.copy();p[1,0,5]+=1
    r=score(p,g,o)
    assert r['new']==1 and r['old']==r['keep']==r['joint']==0
def play(m,x,o,diag='',start=None):
    z=m.start(x)[0] if start is None else start
    hist=[];pred=[];gates=[]
    def read():
        pred.append(predict(m.readout(z)))
    read()
    for pkt in o:
        zz,w=m.step(z,pkt,hist,diag)
        if m.a=='history':hist=(hist+[z])[-8:]
        z=zz;read()
        gates.append(w.squeeze(-1))
    return torch.stack(pred).numpy(),torch.stack(gates).numpy()
def alias(m,x,o,s,alias_split):
    # First sample a private per-scene codebook. The input is then anonymous.
    keys=torch.tensor(demos(alias_split,len(x),741089)[0])
    j=torch.tensor(np.random.default_rng(741090).permutation(len(x)))
    keys=keys[j]
    tags=x[:,:,1]
    idx=(o[:,:,1]==tags[:,1]).long().T
    q=keys.gather(1,idx)
    return keys,q,idx,tags
def main():
    tests();rows=[];ex={};paired={}
    def record(a,s,split,style,mode,p,g,o,extra={}):
        for t in [256,512]:
            r=score(p[:t+1],g[:t+1],o[:t])
            rows.append(dict(a=a,s=s,split=split,style=style,mode=mode,t=t,**r,**extra))
            paired[f'{a}_{s}_{split}_{style}_{mode}_{t}']=(p[t]==g[t]).all(-1)
        if split=='test' and s==7001 and style in ('dense','repeat','swap') and mode in ('normal','RP','two','wrong','nohist'):
            ex[a+'_'+style+'_'+mode]=dict(obs=o[:,0].tolist(),p=p[:,0].tolist(),g=g[:,0].tolist())
    for a in ['v70']+arms:
        print(a,flush=True)
        for s in seeds:
            m=load(a,s)
            for split in ['test','novel']:
                if a=='demo':
                    net=load('split',s)
                    x,o,g=pack(make(split,256,512,741031,'dense'),'cpu')
                    for ab in ['test','novel']:
                        keys,q,idx,tags=alias(m,x,o,s,ab)
                        for name,k in [('zero',0),('one',1),('two',2),('wrong',2)]:
                            seen=(torch.arange(2)[None,:]<k).expand_as(keys)
                            logits=m(q,keys.flip(1) if name=='wrong' else keys,seen)
                            sel=logits.argmax(-1)
                            # Hard retrieval on incoming observations only. Never decode Z.
                            packet=o.clone();packet[:,:,1]=tags.gather(1,sel).T
                            p,w=play(net,x,packet)
                            record(a,s,split,'alias'+ab,name,p,g.numpy(),o.numpy(),dict(mapped=int((sel==idx).sum()),queries=sel.numel()))
                    continue
                sw=a in ('joint','split')
                styles=['swap','dense','repeat'] if sw else ['dense','repeat']
                if split=='test' and not sw:styles+=['quiet','noise']
                for style in styles:
                    data=batch(a,256,512,741031,split,'dense') if style=='swap' else make(split,256,512,741031,style)
                    x,o,g=pack(data,'cpu')
                    modes=['normal']
                    if split=='test' and style in ('repeat','dense'):
                        if a=='v70':modes+=['C','R','P','RP','top']
                        if a=='history':modes+=['nohist']
                    for mode in modes:
                        p,w=play(m,x,o,mode)
                        extra={}
                        if style in ('dense','repeat'):
                            ok=w.argmax(-1)==(data[1][:,:,1]==data[0][:,1,1])
                            extra=dict(route1=int(ok[:32].sum()),route2=int(ok[-32:].sum()))
                        record(a,s,split,style,mode,p,data[2],data[1],extra)
                    if sw and style=='swap':
                        # Donor is the model's encoding of the other binding.
                        x2=x.clone();x2[:,:,1]=x2.flip(1)[:,:,1]
                        z=m.start(x)[0];donor=m.start(x2)[0]
                        p,_=play(m,x,o[1:2],start=torch.cat([z[:,:,:48],donor[:,:,48:]],-1))
                        eq=(p==data[2][1:3]).all(-1)
                        rows[-1].update(edit=int(eq[0].sum()),editboth=int(eq.all(0).sum()))
        Path('scores.json').write_text(json.dumps(rows))
        Path('traces.json').write_text(json.dumps(ex))
        np.savez_compressed('paired.npz',**paired)
if __name__=='__main__':main()
