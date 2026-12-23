import numpy as np,sys,json,torch
from pathlib import Path
from tokenizers import Tokenizer
root=Path(sys.argv[1])/'artifacts'
raw=json.load(open('data.json'));rows=raw['test'];N=len(rows)
seeds=[9101,9102];arms='ABCDES'
def pad(k):return np.array([a[k]+[0]*(30-len(a[k])) for a in rows])
r,p=pad('r'),pad('h')
mask=np.isin(r,[2,3,4]);lang=np.array([a['lang'] for a in rows])
idx=np.arange(N)[:,None]
gold=np.full((N,30,12),-1)
for n,a in enumerate(rows):
    for u,t in enumerate(a['spans']):gold[n,u,:len(t)]=np.array(a['ids'])[t]
dist=np.abs(p-np.arange(30))
assert mask.any(1).all()
allz={};meas={}
for s in seeds:
    for k in arms:
        name=k+str(s)
        ck=torch.load(root/(name+'.pt'),weights_only=True,map_location='cpu')
        assert ck['i']==1200
        if k in 'ES':
            for mix in ck['model']['alpha'].softmax(1).numpy():
                print('mix',name,'peaks',np.argsort(-mix)[:4]+1,'weights',np.round(np.sort(mix)[::-1][:4],3),'depth',round(mix@np.arange(1,25),2))
        with np.load(root/(name+'.npz')) as f:z=dict(f)
        allz[k,s]=z
        for mode,g in z.items():
            if mode in ('lex','merge'):continue
            u=k if mode=='normal' else k+mode
            role=g[:,:,0]==r;head=g[:,:,1]==p
            assert (g[:,:,1]<np.array([len(a['w']) for a in rows])[:,None]).all()
            v=[role,head,role&head]
            if mode=='normal':
                w=(z['lex']==gold).all(2)
                v.append(role&head&w&w[idx,p])
            meas.setdefault(u,[]).append(np.stack(v,axis=-1))
for k in meas:meas[k]=np.stack(meas[k]).mean(0)
def scores(g,k):return np.round(meas[k][g].mean(0)*100,2)
def report(g,label):
    print(label,int(g.sum()))
    for k in arms:print(k,*scores(g,k))
report(mask,'all')
for k in meas:
    if k not in arms:print(k,*scores(mask,k))
for l in ['en','zh']:report(mask&(lang[:,None]==l),l)
for t in [2,3,4]:report(r==t,raw['roles'][t])
report(mask&(dist>=4),'far')
for s in seeds:
    for k in arms:
        o=allz[k,s]['normal'];a=o[:,:,0]==r;b=o[:,:,1]==p
        print(s,k,'R P both',*[int((v&mask).sum()) for v in (a,b,a&b)])
rng=np.random.default_rng(100)
w=rng.multinomial(N,np.full(N,1/N),size=4000).astype(float)
den=w@mask.sum(1)
for k,l in [('E','A'),('B','A'),('C','A'),('D','A'),('E','C'),('E','B'),('S','E'),('S','Sswap'),('S','Smean'),('E','Euniform')]:
    d=meas[k][:,:,:3]-meas[l][:,:,:3]
    ci=np.percentile(100*(w@(d*mask[:,:,None]).sum(1))/den[:,None],[2.5,97.5],axis=0)
    print(k,l,'delta',np.round(100*d[mask].mean(0),2),'lo/hi',np.round(ci.T,2).tolist())
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
with open('EXAMPLES.md','w',encoding='utf8') as f:
    print('# v100 · Decoder and addresses, seed 9101\n\nEach row gives role, recovered source and target, then one-based predicted word address. UD is the reference.\n',file=f)
    for n,a in enumerate(rows):
        print('##',n,a['sid'],'\n\n',(' ' if lang[n]=='en' else '').join(a['w']),'\n',file=f)
        for j in np.where(mask[n])[0]:
            print('- UD',raw['roles'][r[n,j]],a['w'][j],'→',a['w'][p[n,j]],int(p[n,j]+1),file=f)
            for k in arms:
                z=allz[k,9101];role,head=z['normal'][n,j]
                def word(t):return tok.decode([int(i) for i in z['lex'][n,t] if i>=0]).strip()
                print('  -',k,raw['roles'][role],word(j),'→',word(head),int(head+1),file=f)
        print(file=f)
for l in ('en','zh'):
    ok={k:meas[k][:,:,2] for k in arms}
    for target in ((ok['A']==0)&(ok['E']==1),(ok['A']==1)&(ok['E']==0),(ok['S']==1)&(ok['E']==0),(ok['E']==0)&(ok['S']==0)):
        print(l,[(int(n),int(j)) for n,j in np.argwhere(target&mask&(lang[:,None]==l))[:6]])
