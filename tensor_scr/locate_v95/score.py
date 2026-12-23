import json,numpy as np,sys
from tokenizers import Tokenizer
from pathlib import Path
root=Path(sys.argv[1])/'artifacts'
panel=int(sys.argv[2]);tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
raw=json.load(open('data.json'));rows=raw['test']
idx=np.array([n for n,a in enumerate(rows) if a['panel']==panel])
rows=[rows[i] for i in idx];N=len(rows);I=np.arange(N)
i,h,j=np.array([a['q'] for a in rows]).T
r=np.array([a['r'][t] for a,t in zip(rows,i)])
lang=np.array([a['lang'] for a in rows])
def load(k):
    with np.load(root/(k+'.npz')) as f:return {a:f[a][idx] for a in f.files}
def pct(x):return round(100*x.mean(),2) if len(x) else None
def ci(x):
    a=x.astype(float)
    lo,hi=np.percentile(np.random.default_rng(9501).choice(a,(3000,len(a))).mean(1)*100,[2.5,97.5])
    return [pct(a),round(float(lo),2),round(float(hi),2)]
A=load('A')['native']
native=(A[:,:,0]*[1,-1]>0)
K=['B8','B16','B24','C','D','E']
z={k:load(k) for k in K}
near=abs(i-h)<abs(i-j);far=abs(i-h)>abs(i-j)
def calc(y):
    pp=y['head'][I,i];rr=y['role'][I,i]
    assert np.isfinite(pp).all() and np.isfinite(rr).all()
    head=pp.argmax(1)==h;role=rr.argmax(1)==r
    d=dict(pair=pp[I,h]>pp[I,j],head=head,role=role,both=head&role)
    if 'lex' in y:
        def lex(t):
            return np.array([l[l>=0].tolist()==[a['ids'][p] for p in a['spans'][u]] for a,u,l in zip(rows,t,y['lex'][I,t])])
        d.update(words=lex(i)&lex(h),joint=head&role&lex(i)&lex(h))
    return d
m={k:calc(y) for k,y in z.items()}
def report(g):
    print('n',g.sum(),'nearest',pct(near[g]),'A balanced, strict, top1 valid',pct(native[g]),pct(native[g].all(1)),pct(np.isin(A[g,:,1],[32,33])))
    for k in K:print(k,*(str(t)+'='+str(pct(v[g])) for t,v in m[k].items()))
def example(n):
    a=rows[n];w=a['w'];u,t,s=a['q']
    print(a['sid'],(' ' if lang[n]=='en' else '').join(w))
    print('gold',w[u],raw['roles'][r[n]],w[t],'other',w[s])
    print('A',*[w[[t,s][int(not b)]] for b in native[n]])
    for k in K:
        y=z[k];head=y['head'][n,u].argmax();role=y['role'][n,u].argmax()
        def word(b):return tok.decode([int(x) for x in y['lex'][n,b] if x>=0]).strip() if 'lex' in y else w[b]
        print(k,'pair',w[t if m[k]['pair'][n] else s],'open',word(u),raw['roles'][role],word(head),'address',w[head])
if __name__=='__main__':
    print('panel',panel)
    for g in (I>=0,lang=='en',lang=='zh',far):report(g)
    for k in ['B16','B24','D','E']:
        for t in m[k]:
            a,b=m[k][t],m['C'][t]
            print(k,t,'vs C',ci(a*1-b*1),'wins losses',sum(a&~b),sum(b&~a))
    for g in (lang=='en',lang=='zh'):
        for n in I[g][:2]:example(n)
