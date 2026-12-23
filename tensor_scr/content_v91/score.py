from pathlib import Path
import numpy as np, json,sys
root=Path(sys.argv[1])/'artifacts'
data=json.load(open('data.json'));rows=data['test']
words=np.asarray(json.load(open(root/'words.json')))
R=data['roles'];S=data['syn']
idx=np.arange(len(rows))
def pad(key,v):return np.array([a[key]+[v]*(32-len(a[key])) for a in rows])
W=pad('w','');H=pad('h',0);R0=pad('r',0);valid=W!='';active=R0>0
tags=np.array([a['tag'] for a in rows])
ud=tags=='ud';pair=tags=='pair';probe=tags=='probe';coord=tags=='coord'
long=np.array([[len(x)>1 for x in a['spans']]+[False]*(32-len(a['w'])) for a in rows])
unseen=~np.isin(W,list({w for a in data['train'] for w in a['w']}))
def table(label,headers,body):
    print('\n## '+label+'\n')
    print('|'+headers+'|\n|'+'---|'*(headers.count('|')+1))
    for line in body:print('|'+'|'.join(map(str,line))+'|')
def frac(x):return f'{x.sum()}/{x.size}'
def same(a,b):return (a[...,0]==b[...,0])&((a[...,0]==0)|(a[...,1]==b[...,1]))
def focus(i):
    f=rows[i]['focus']
    return f[1:3] if coord[i] else f[:2]
lex=[];graph=[];edit=[];examples=[];probes=[];alltext=[]
for path in sorted(root.glob('*.npz')):
    name=path.stem
    with np.load(path) as f:d=dict(f)
    assert (words[d['idx']][valid]==W[valid]).all()
    o=d['out'];hit=same(o,np.stack([R0,H],-1));ok=words[d['lex']]==W
    for k in ('old','lex'):
        good=words[d[k]]==W
        nums=np.array([good[i,focus(i)] for i in idx[coord]])
        lex.append([name,k,frac(nums),frac(nums.all(1)),frac(good[pair,2]),frac(good[pair,2].reshape(-1,2).all(1)),frac(good[probe,2].reshape(-1,2).all(1)),frac(good[ud][valid[ud]]),frac(good[ud][long[ud]]),frac(good[ud][(unseen&valid)[ud]])])

    mask=active&ud[:,None]
    total=hit&ok&ok[idx[:,None],H]
    graph.append([name,frac(hit[mask]),frac(total[mask])]+[frac((hit|~valid).all(1)[tags==t]) for t in ('voice','attr','coord','nest')]+[frac((total|~active).all(1)[coord]),frac(same(o,d['permuted'])[valid])])
    for tag,op in [('attr','swapP'),('voice','swapR'),('voice','swapSem'),('coord','swapR')]:
        base=[];clean=[];joint=[];eligible=[]
        for i in idx[tags==tag]:
            p=focus(i);yes=hit[i,p].all()
            base.append(yes)
            if not yes:continue
            target=o[i].copy();target[p]=target[p[::-1]]
            correct=same(target,d[op][i])[valid[i]].all()
            clean.append(correct)
            joint.append(correct and ok[i,rows[i]['focus']].all())
        edit.append([name,tag,op,sum(base),len(base),sum(clean),sum(joint)])
    probes.append([name]+list(words[d['lex'][probe,2]][:12]))
    if name!='D19101':continue
    for i,a in enumerate(rows):
        n=len(a['w']);item={'id':a['sid'],'text':' '.join(a['w']),'rows':[],'edits':{}}
        def addr(t):return f"Z{1+a['z'][t]}.{1+a['z'][:t].count(a['z'][t])}"
        for j,t in enumerate(a['w']):
            u,v=o[i,j]
            item['rows'].append([addr(j),t,words[d['old'][i,j]],words[d['lex'][i,j]],S[d['syn'][i,j]],R[d['sem'][i,j]],addr(d['ptr'][i,j]),R[u],addr(v) if u else '-'])
        for op in ['out']+{'voice':['swapR','swapSem'],'coord':['swapR'],'attr':['swapP']}.get(tags[i],[]):
            item['edits'][op]=' / '.join(f"{words[d['lex'][i,t]]}[{R[u]}]→{words[d['lex'][i,j]]}" for t,(u,j) in enumerate(d[op][i,:n]) if u)
        alltext.append(item)
    for tag in ['voice','attr','coord','probe','pair','ud']:
        indexes=idx[tags==tag]
        examples.extend(indexes[:(12 if tag=='probe' else 2 if tag in ['pair','voice'] else 3 if tag=='coord' else 1)])
        fail=[i for i in indexes if not total[i,active[i]].all()]
        if fail:examples.append(fail[0])
    examples.append(next(i for i in idx[ud] if rows[i]['lang']=='zh'))
assert len(graph)==16
print('# v91 locked evaluation. Same items, two seeds. Ordered lexical head = lex.')
table('Content','arm|head|axis|both|packed|both orders|probe pairs|UD|UD multiple|UD unseen',lex)
table('Graph','arm|UD role+head|UD plus words|voice|attr|coord|nested|coord plus words on all positive edges|reordered rows',graph)
table('Edit counts','arm|set|edit|eligible|all|clean|clean plus focus words',edit)
table('Hand probes','arm|'+'|'.join(W[probe,2][:12]),probes)
json.dump(alltext,open('translations.json','w'),indent=1,ensure_ascii=False)
sys.stdout=open('EXAMPLES.md','w')
print('# D1 seed 9101, selected beginnings and first joint failures. Addresses one based. C columns are decoded words. R columns are probes. OTHER head omitted.')
for i in dict.fromkeys(examples):
    a=alltext[i]
    table(a['id']+' — '+a['text'],'row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head',a['rows'])
    for op,line in a['edits'].items():print('\n**'+op+'** '+line)

