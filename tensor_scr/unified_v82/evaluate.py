from net import *
import json,importlib.util
from pathlib import Path
torch.set_num_threads(5)
old=Path('../mention_v81')
spec=importlib.util.spec_from_file_location('v81',old/'net.py')
v81=importlib.util.module_from_spec(spec);spec.loader.exec_module(v81)
def scalar(z):return ids(z).tolist()
def addr(a):return a.mean(1).argmax(1)
def stats(t,z,y,a):
    return dict(addr=addr(a)==t.addr,top=addr(a),mass=a.mean(1).gather(1,t.addr[:,None])[:,0],motion=exact(z,t.motion),end=exact(y,t.end),cell=ids(y)[:,1,0])
@torch.no_grad()
def measure(m,t,version,example=False):
    x,e,q=t[:3];n,l=x.shape[:2]
    if version==81:
        z,y,a,_=m(x,e,q);d=stats(t,z,y,a)
        d['joint']=d['motion']&d['addr']&d['end']
    else:
        pref=m.prefix(x,e,q)
        z,s,_,cache=m.step(pref)
        y,r,a,_=m.step(z[:,None],cache)
        assert a.size(-1)==(l+1)*4 and cache[1].shape[2]==a.size(-1)
        d=stats(t,z,y,a)
        d.update(stop=(s<0)&(r>0),early=s>=0,action=addr(a)>=l*4)
        d['strict']=d['motion']&d['end']&d['stop']
        d['joint']=d['strict']&d['addr']
        def trial(name,v=z,ctx=cache,**kw):
            u,b,h,_=m.step(v[:,None],ctx,**kw)
            d[name]=exact(u,t.end)
            d[name+'Addr']=addr(h)==t.addr
            return u,h,b
        trial('teacher',t.motion)
        trial('oracle',override=F.one_hot(t.addr,4*(l+1)).float())
        trial('shift',shift=1)
        trial('zero',torch.zeros_like(z))
        if example:
            def show(u,h,b):
                return dict(end=scalar(u)[0],top=int(addr(h)),mass=float(h.mean(1).max()),stop=bool(b>0),record=h[0].reshape(-1,l+1,4).sum(2).tolist())
            res=dict(base=show(y,a,r),motion=scalar(z)[0],early=bool(s>=0))
            for k,start,row,sl in [('P',49,1,slice(48,64)),('C',13,2,slice(0,32))]:
                donor=e.clone();donor[...,start:start+2]=e[...,start:start+2].flip(-1)
                donor_z=m.step(m.prefix(x,donor,q))[0]
                zz=z.clone();zz[:,row,sl]=donor_z[:,row,sl]
                res[k]=show(*trial(k,zz))
            swapped=x.clone()
            ma=int(x[0,4,:,41].argmax());mb=int(x[0,5,:,41].argmax())
            swapped[0,4,ma],swapped[0,5,mb]=x[0,5,mb],x[0,4,ma]
            zs,_,_,cs=m.step(m.prefix(swapped,e,q))
            res['swap']=show(*trial('swap',zs,cs))
            res['forced']=show(*trial('forced',override=F.one_hot(t.addr,4*(l+1)).float()))
            return res
    return [{k:v[j].item() for k,v in d.items()} for j in range(n)]
with open('rows.jsonl','x') as f,open('bob.jsonl','x') as b:
    for version in [82,81]:
        for arm in 'BC':
            for seed in (version*100+1,version*100+2):
                if version==81:
                    m=v81.Net(arm)
                    root=old/'aux/scr8102' if arm=='B' else old/'scr8101'
                else:m=Net(arm);root=Path('scr8201')
                m.load_state_dict(torch.load(root/'artifacts'/f'{arm}{seed}.pt',map_location='cpu',weights_only=True)['weights'])
                m.eval()
                if version==82:
                    print(json.dumps(dict(arm=arm,seed=seed,**measure(m,batch(1,8,75501,test=True,bob=True),82,True))),file=b,flush=True)
                for l in [8,32,128,256,512]:
                    t=batch(96,l,282000+l,test=True)
                    data=[]
                    for j in range(0,96,8):
                        data.extend(measure(m,Batch(*(v[j:j+8] for v in t)),version))
                    for j,v in enumerate(data):
                        print(json.dumps(dict(version=version,arm=arm,seed=seed,length=l,j=j,ref=int(t.addr[j]),**v)),file=f)
                    f.flush()
                    print(arm,seed,l,sum(v['joint'] for v in data),flush=True)
