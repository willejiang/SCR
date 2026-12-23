import json,numpy as np,sys
from pathlib import Path
root=Path(sys.argv[1])/'artifacts'
raw=json.load(open('data.json'));rows=raw['test'];L=30
def pad(key):return np.array([a[key]+[0]*(L-len(a['w'])) for a in rows])
r=pad('r');h=pad('h');gold=np.where(r>0,r*L+h,0)
I=np.arange(len(rows))
mask=np.arange(L)<np.array([len(a['w']) for a in rows])[:,None]
valid=(r>0)&mask
lang=np.array([a['lang'] for a in rows])
complex_=np.array([a['complex'] for a in rows])
y=np.full((*mask.shape,12),-1)
for i,a in enumerate(rows):
    for j,sp in enumerate(a['spans']):y[i,j,:len(sp)]=[a['ids'][s] for s in sp]
def edge(z):return np.where(z[:,:,0]>0,z[:,:,0]*L+z[:,:,1],0)
def table(label,cols,lines):
    print('\n## '+label+'\n\n|'+cols+'|\n|'+'---|'*(cols.count('|')+1))
    for l in lines:print('|'+'|'.join(map(str,l))+'|')
def rate(a):return f'{a.sum()}/{a.size}'
def pct(a):return round(100*a.mean(),2) if a.size else '-'
def info(x):return (x.sum(1))
models=[a+b for a in 'ABCD' for b in '01'];seeds=[9101,9102]
graphs=[];edits=[];common=[];gates=[];meas={};groups={};checks={}
for k in models:
    for seed in seeds:
        name=k+str(seed)
        with np.load(root/(name+'.npz')) as f:d=dict(f)
        g=d['merge'].astype(bool)
        assert np.all(g==d['merge']) and not g[:,-1].any() and not np.any(g&np.roll(g,1,1))
        assert not np.any(g&~(mask&np.roll(mask,-1,1)))
        groups[name]=g
        o=edge(d['out']);hit=o==gold;lex=(y==d['lex']).all(2);end=hit&lex&lex[I[:,None],h]
        V=valid&complex_[:,None];J=mask&complex_[:,None]
        meas[name]=dict(edges=info(hit&V),joint=info(end&V),words=info(lex&J),merges=info(g&J))
        for group in ['all','en','zh']:
            m=complex_&((lang==group) if group!='all' else True)
            sel=valid&m[:,None];pred=(o>0)&mask&m[:,None];wordmask=mask&m[:,None]
            graphs.append([name,group,rate(g[wordmask]),rate(lex[wordmask]),rate(hit[sel]),pct(hit[sel]),pct(hit[pred]),rate(end[sel]),pct(end[sel]),rate((hit|~mask).all(1)[m]),rate((edge(d['split'])==gold)[sel])])
        for op in 'RP':
            xy=np.array([a[op] for a in rows]);yes=xy[:,0]>=0
            x,z=xy.clip(min=0).T
            after=edge(d[op])
            eligible=yes&hit[I,x]&hit[I,z]
            target=o.copy();target[I,x]=o[I,z];target[I,z]=o[I,x]
            ok=(after==target)|~mask
            achieved=ok[I,x]&ok[I,z]
            clean=ok.all(1)&eligible
            ok[I,x]=True;ok[I,z]=True;spill=~ok.all(1)
            word=lex[I,x]&lex[I,z]&lex[I,h[I,x]]&lex[I,h[I,z]]
            paired=g|np.roll(g,1,1);touch=paired[I,x]|paired[I,z]
            if k[0]=='D' or (k[0]=='C' and op=='P'):
                assert (eligible==clean).all()
            if op=='R' and k[0] in 'BD':assert np.array_equal(d['out'][:,:,1],d[op][:,:,1])
            if op=='P':assert np.array_equal(d['out'][:,:,0],d[op][:,:,0])
            checks[name,op]=(eligible,clean,word)
            meas[name][op+'clean']=clean;meas[name][op+'joint']=clean&word
            for group in ['all','en','zh']:
                sel=yes&((lang==group) if group!='all' else True);e=sel&eligible
                edits.append([name,group,op,sel.sum(),e.sum(),achieved[e].sum(),spill[e].sum(),clean[e].sum(),pct(clean[e]),(word&clean)[sel].sum(),pct((word&clean)[sel]),rate(clean[e&touch]),rate(clean[e&~touch])])
for seed in seeds:
    for op in 'RP':
        for key in ['0','1','both']:
            names=[k+str(seed) for k in models if key=='both' or key==k[1]]
            e=np.logical_and.reduce([checks[n,op][0] for n in names])
            for name in names:
                _,ok,word=checks[name,op]
                common.append([key,name,op,e.sum(),ok[e].sum(),(ok&word)[e].sum()])
for k in models:
    f,b=[groups[k+str(s)] for s in seeds]
    for group in ['all','en','zh']:
        m=complex_&((lang==group) if group!='all' else True)
        sel=mask&m[:,None];allow=sel&np.roll(sel,-1,1);allow[:,-1]=False
        a=f&sel;c=b&sel
        i=(a&c).sum();u=(a|c).sum()
        expected=(a.sum(1)*c.sum(1)/allow.sum(1).clip(min=1)).sum()
        gates.append([k,group,a.sum(),c.sum(),sel.sum(),i,u,round(100*i/max(u,1),2),round(expected,1),rate((a==c).all(1)[m]),pct(a[sel]),pct(c[sel])])
print('# v94 exact held-out counts. Last four characters = checkpoint. Suffix 1 adds edit training.')
table('Complex sentences','model|set|merges|word|edge|recall %|prec %|joint|joint %|whole|forced unmerged edges',graphs)
table('Local edits (all matched sentences)','model|set|op|N|eligible|both|spill|clean|clean % eligible|clean+words|joint % N|clean touches pair|clean singletons',edits)
table('Common initially correct subset','training|model|op|eligible|clean|clean+words',common)
table('Boundary stability','model|set|n1|n2|words|intersection|union|Jaccard %|expected overlap uniform locations|identical sentences|%1|%2',gates)
# Paired resampling across texts, no claim about unseen seeds
rng=np.random.default_rng(9400)
bs=[]
for group in ['en','zh','all']:
    indices=[i for i,a in enumerate(rows) if group=='all' or a['lang']==group]
    labels=[(rows[i]['sid'].rsplit('-',1)[0] if rows[i]['lang']=='en' else 'zh'+str(int(rows[i]['sid'].split('-s')[-1])//40)) for i in indices]
    _,idc=np.unique(labels,return_inverse=True)
    n=idc.max()+1
    counts=rng.multinomial(n,np.ones(n)/n,2000)
    def cluster(v):return np.bincount(idc,weights=v[indices],minlength=n)
    for lhs,rhs in [('B1','A1'),('C1','A1'),('D1','A1'),('D1','C1'),('D1','B1')]+[(a+'1',a+'0') for a in 'ABCD']:
        for key in ['edges','joint','Rjoint','Pjoint']:
            den=info(valid&complex_[:,None]) if key in ['edges','joint'] else np.array([a[key[0]][0]>=0 for a in rows])
            def average(k):return np.mean([meas[k+str(s)][key] for s in seeds],axis=0)
            delta=cluster(average(lhs)-average(rhs));base=cluster(den)
            draw=100*(counts@delta)/(counts@base).clip(min=1)
            bs.append([group,lhs+' vs '+rhs,key,n,round(100*delta.sum()/base.sum(),2),*np.quantile(draw,[.025,.975]).round(2)])
table('Paired descriptive intervals (percentage points)','set|contrast|metric|clusters|mean|low|high',bs)
