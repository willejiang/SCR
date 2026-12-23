import json,numpy as np,sys
from pathlib import Path
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
raw=json.load(open('data.json'));rows=raw['test'];roles=raw['roles']
root=Path(sys.argv[1])/'artifacts';arms='ABCD'
def table(title,col,vals):
    print('\n## '+title+'\n')
    print('|'+col+'|\n|'+'---|'*(1+col.count('|')))
    for a in vals:print('|'+'|'.join(map(str,a))+'|')
def decode(t):
    u=[int(x) for x in t if x>=0]
    if any(tok.id_to_token(j) is None for j in u):return '⟨invalid⟩'
    s=tok.decode(u,skip_special_tokens=False)
    return s.strip().replace('|','¦').replace('\n','↵') or '⟨space⟩'
def edge(a):return {i:(int(r),int(j)) for i,(r,j) in enumerate(a) if r}
def gold(a):return {i:(r,h) for i,(r,h) in enumerate(zip(a['r'],a['h'])) if r}
def parent(m,j):return j-int(j>0 and m[j-1])
def safe(n,t):return f'{n}/{t}'
def pct(n,t):return '–' if not t else f'{100*n/t:.2f}'
def load(k):
    with np.load(root/(k+'.npz')) as f:return dict(f)
stats=[];edits=[];diag=[];common=[];examples=[];measures={};strata=[];more=[]
for seed in [9101,9102]:
    d={k:load(k+str(seed)) for k in arms}
    for lang in ['en','zh']:
        I=[i for i,a in enumerate(rows) if a['lang']==lang]
        J=[i for i in I if rows[i]['complex']]
        if seed==9101:
            for op in ['R','P']:
                examples.append(next(i for i in J if op in rows[i]['edits']))
        for k in arms:
            t=d[k];name=k+str(seed)
            group=[]
            for i in J:
                a=rows[i];n=len(a['w']);m=t['merge'][i,:n]
                assert not m[-1] and not (m[1:]*m[:-1]).any()
                g=gold(a);o=edge(t['out'][i,:n])
                wl=[list(v[v>=0])==[a['ids'][j] for j in s] for v,s in zip(t['lex'][i],a['spans'])]
                matches=[j for j in g if g[j]==o.get(j)]
                joint=sum(wl[j] and wl[g[j][1]] for j in matches)
                def hits(key):
                    e=edge(t[key][i,:n])
                    return sum(e.get(j)==u for j,u in g.items())
                z=int(m.sum())
                group.append([n,z,len(g),len(o),sum(wl),len(matches),joint,int(g==o),*[hits(key) for key in ['random','split','noR','noP']],sum(m[j] for j in range(n) if a['B'][j]),sum(m[j] for j in range(n) if a['C'][j]),sum(m[j] for j in range(n) if a['r'][j]==4 or (j+1<n and a['r'][j+1]==4)),sum(a['r'][j]==6 for j in matches),a['r'].count(6)])
                if seed==9101 and lang=='en' and k=='A':assert z==0
            measures[name,lang]=np.array(group,dtype=int)
            n,z,ng,no,wl,hit,joint,exact,rand,split,nor,nop,mb,mc,attr,cl,ncl=map(int,np.sum(group,axis=0))
            stats.append([name,lang,len(J),safe(z,n),safe(wl,n),safe(hit,ng),pct(hit,ng),pct(hit,no),safe(joint,ng),pct(joint,ng),safe(exact,len(J)),safe(cl,ncl)])
            diag.append([name,lang,safe(hit,ng),rand,split,nor,nop,safe(mb,z),safe(mc,z),safe(attr,z)])
            for op in ['R','P']:
                total=elig=bind=succ=lex=trim=coll=alias=0
                commonids=[]
                for i in I:
                    a=rows[i]
                    if op not in a['edits']:continue
                    total+=1;x,y=a['edits'][op];n=len(a['w']);g=gold(a)
                    o=edge(t['out'][i,:n]);after=edge(t[op][i,:n])
                    m=t['merge'][i]
                    alias+=parent(m,x)==parent(m,y)
                    if not all(o.get(j)==g[j] for j in (x,y)):continue
                    elig+=1;goal=o.copy();goal[x],goal[y]=o[y],o[x]
                    ok=after==goal
                    focus=[x,y,g[x][1],g[y][1]]
                    correct=all(list(t['lex'][i,j][t['lex'][i,j]>=0])==[a['ids'][s] for s in a['spans'][j]] for j in focus)
                    bind+=all(after.get(j)==goal[j] for j in (x,y))
                    coll+=any(after.get(j)!=o.get(j) for j in range(n) if j not in [x,y])
                    succ+=ok;lex+=ok and correct
                    trim+=ok and all(decode(t['lex'][i,j])==a['w'][j] for j in focus)
                    if all(all(tuple(v['out'][i,j])==g[j] for j in (x,y)) for v in d.values()):
                        commonids.append((ok,ok and correct))
                    if seed==9101 and k in 'CD' and not ok and lang=='en' and (k,op) not in [v[:2] for v in more]:
                        more.append((k,op,i))
                edits.append([name,lang,op,total,alias,elig,bind,coll,succ,lex,trim])
                common.append([name,lang,op,len(commonids),sum(x for x,y in commonids),sum(y for x,y in commonids)])
    if seed==9101:
        sample=d
print('# v93 original counts. No pooling of seeds. Graph metrics restricted to complex subset. Edits include all eligible sentence types.')
table('Complex subset','arm|lang|N|merges/words|word EM|edges|recall %|precision %|edge + words|joint %|graph|clause',stats)
table('Frozen checks and predicted boundaries','arm|lang|edges|random|split|zero R|zero P|B target overlap|C target overlap|touching ATTR',diag)
table('All edits','arm|lang|op|N|same row|eligible|target met|collateral|clean|clean+exact words|clean+trimmed',edits)
table('Initially both correct for all arms','arm|lang|op|eligible|clean|clean+words',common)
rng=np.random.default_rng(9394);bs=[]
for lang in ['en','zh']:
    indices=[i for i,a in enumerate(rows) if a['complex'] and a['lang']==lang]
    clusters=[rows[i]['sid'].rsplit('-',1)[0] if lang=='en' else int(rows[i]['sid'].split('-s')[-1])//40 for i in indices]
    groups=np.unique(clusters,return_inverse=True)[1]
    weights=rng.multinomial(max(groups)+1,np.ones(max(groups)+1)/(max(groups)+1),2000)[:,groups]
    for k,h in ['BA','CA','DA','DC','CB']:
        val=lambda j:sum(measures[j+str(s),lang] for s in (9101,9102))
        a=val(k);b=val(h)
        for field,nm in [(5,'edges'),(6,'joint')]:
            delta=a[:,field]-b[:,field];draws=100*(weights@delta)/(weights@a[:,2])
            bs.append([lang,k+'−'+h,nm,len(set(clusters)),round(100*delta.sum()/a[:,2].sum(),2),*[round(v,2) for v in np.quantile(draws,[.025,.975])]])
table('Descriptive paired bootstrap, seed mean percentage points','lang|contrast|metric|clusters|mean|low|high',bs)
sys.stdout=open('EXAMPLES.md','w')
print('# First complex edit examples, short clauses and first eligible C/D failures, seed 9101\n\nC shown through frozen lexical decoder. R and P are decoded per-member role and destination, one-based word addresses. OTHER is omitted. Vertical separator · within a row marks two members.')
examples.extend(i for i,a in enumerate(rows) if a['sid'] in ['GUM_vlog_studying-32','GUM_academic_discrimination-20','test-s239','test-s242'])
for i in dict.fromkeys(examples+[v[2] for v in more]):
    a=rows[i];n=len(a['w']);w=a['w'];g=gold(a)
    print('\n## '+a['sid']+'\n\n'+' '.join(w))
    print('\nReference edits by word number', {k:[j+1 for j in v] for k,v in a['edits'].items()})
    def out(e,ww,j):return f'{roles[e[j][0]]}→{ww[e[j][1]]}({e[j][1]+1})' if j in e else '–'
    print('\nWeak labels  '+' / '.join(w[j]+' '+out(g,w,j) for j in g))
    for k,t in sample.items():
        m=t['merge'][i];ww=[decode(v) for v in t['lex'][i,:n]]
        e=edge(t['out'][i,:n]);lines=[]
        for j in range(n):
            if parent(m,j)!=j:continue
            js=range(j,j+1+int(m[j]))
            lines.append(['+'.join(str(l+1) for l in js),' · '.join(w[l] for l in js),' · '.join(ww[l] for l in js),' · '.join(out(e,ww,l) for l in js)])
        table(k+' — '+str(len(lines))+' rows','word|source|C|R → P',lines)
        print('\nDecoder  '+' '.join(ww))
        for op,p in a['edits'].items():
            after=edge(t[op][i,:n]);changed=[j for j in range(n) if after.get(j)!=e.get(j)]
            print('\nSwap '+op+'  '+(' / '.join(f'{ww[j]}({j+1}) {out(e,ww,j)} ⇒ {out(after,ww,j)}' for j in changed) or 'unchanged'))

