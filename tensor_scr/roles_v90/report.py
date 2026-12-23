import json,numpy as np,sys
from pathlib import Path
raw=json.load(open('data.json'))
rows=raw['test'];root=Path(sys.argv[1])/'artifacts'
bank=np.asarray(json.load(open(root/'words.json')))
roles=raw['roles'];syn=raw['syn']
seen={t for a in raw['train'] for t in a['w']}
def tab(k,d):
    return np.asarray([a[k]+[d]*(32-len(a[k])) for a in rows])
w=tab('w','');valid=w!='';r=tab('r',0);h=tab('h',0);nz=r>0
z=tab('z',0)
group=np.array([a['lang'] if a['tag']=='ud' else a['tag'] for a in rows])
ix=np.arange(len(rows))
keys=['out','noC','noR','noP','noFree','freeOnly','local','permuted','swapP','swapR','swapSem','swapC','forceP']
def correct(d):
    return (d[:,:,0]==r)&((d[:,:,1]==h)|~nz)
def same(d,b):
    return (d[:,0]==b[:,0])&((d[:,1]==b[:,1])|(b[:,0]==0))
def rate(b):
    return f'{b.sum()}/{b.size}' if b.size else '-'
def table(title,cols,vals):
    print('\n## '+title+'\n')
    print('|'+cols+'|\n|'+'---|'*(1+cols.count('|')))
    for a in vals:print('|'+('|'.join(map(str,a)))+'|')
print('# v90 held-out counts\n\nEach seed sees the same items. All edge metrics exclude lexical retrieval unless marked. Graph requires OTHER to stay empty. Extra pairs have partial references. Edits require two correct original edges. Clean also preserves all other decoded edges, including omissions. Raw P denotes encoder top address.')
stats=[];ctrl=[];ed=[];abl=[];detail=[];real=[];focus=[];reps=[];examples=[]
for k in 'ABCDEF':
  for seed in (9001,9002):
    name=k+str(seed)
    with np.load(root/(name+'.npz')) as f:d=dict(f)
    o=d['out'];lex=bank[d['lex']];word=lex==w
    hit={j:correct(d[j]) for j in keys}
    graph=(hit['out']|~valid).all(1)
    ptr=d['ptr']==h
    joint=hit['out']&word&word[ix[:,None],h]
    meta=lambda key: np.array([a.get(key,-1) for a in rows])
    for g in ['en','zh']:
        m=group==g;v=m[:,None]&valid;n=v&nz
        pred=(o[:,:,0]>0)&v
        stats.append([name,g,rate((o[:,:,0]==r)[n]),rate(ptr[n]),rate((o[:,:,1]==h)[n]),rate(hit['out'][n]),rate((hit['out']&nz)[pred]),rate(joint[n]),rate(graph[m]),rate(word[v]),rate(word[v&~np.isin(w,list(seen))])])
    for g in ['voice','extra','attr','coord','nest']:
        m=group==g
        fmask=np.zeros_like(nz)
        for i in ix[m]:fmask[i,rows[i]['focus']]=True
        full=(hit['out']|~fmask).all(1)
        line=[name,g,rate(full[m]),rate((joint|~fmask).all(1)[m]),rate(graph[m]) if g!='extra' else '-']
        if g in ('voice','extra'):
            line.extend([rate(full[m&(meta('voice')==j)]) for j in range(2)]+[rate(full[m].reshape(-1,2).all(1)),rate((joint|~fmask).all(1)[m].reshape(-1,2).all(1))])
        elif g=='nest':
            deep=m&(meta('depth')==2)
            line.extend([rate(graph[m&~deep]),rate(graph[deep]),rate(ptr[deep[:,None]&(r==6)]),rate((hit['local']|~valid).all(1)[deep])])
        elif g=='coord':line.extend([rate(full[m&(meta('fmt')==j)]) for j in range(3)]+['-'])
        else:line.extend([rate(ptr[m[:,None]&(r==4)])]+['-']*3)
        ctrl.append(line)
        if g=='nest':continue
        for op in ['swapR','swapSem','swapP']+(['forceP'] if g=='attr' else []):
            eligible=[];changed=[];success=[];clean=[];both=[]
            for i in ix[m]:
                a=rows[i];p=a['focus'][1:3] if g=='coord' else a['focus'][:2]
                if not hit['out'][i,p].all():continue
                eligible.append(i)
                mask=valid[i].copy();mask[p]=False
                u=d[op][i]
                changed.append(not same(u[p],o[i,p]).all())
                ok=same(u[p],o[i,p[::-1]]).all()
                success.append(ok)
                clean.append(ok and same(u[mask],o[i,mask]).all())
                both.append(clean[-1] and word[i,a['focus']].all())
            ed.append([name,g,op,len(eligible),sum(changed),sum(success),sum(clean),sum(both)])
    for g in ['UD','controlled','extra']:
        n=({'UD':np.isin(group,['en','zh']),'controlled':np.isin(group,['attr','coord','nest','voice']),'extra':group=='extra'}[g])[:,None]&nz
        abl.append([name,g]+[rate(hit[j][n]) for j in keys[:7]]+[int(((hit['permuted']!=hit['out'])&n).sum()),sum(int((~same(d['permuted'][i,valid[i]],o[i,valid[i]])).sum()) for i in ix[n.any(1)])])
    if name!='F9001':continue
    for i,a in enumerate(rows):
        g=group[i];n=len(a['w'])
        def addr(t):return 'Z%d.%d'%(1+z[i,t],1+int((z[i,:t]==z[i,t]).sum()))
        def graphstr(key):
            return ' / '.join('%s[%s]→%s'%(lex[i,t],roles[u],lex[i,j]) for t,(u,j) in enumerate(d[key][i,:n]) if u)
        item={'id':a['sid'],'text':' '.join(a['w']),'rows':[], 'decoded':{}}
        for t in range(n):
            j=int(d['ptr'][i,t]);u,b=o[i,t]
            item['rows'].append([addr(t),w[i,t],lex[i,t],syn[d['syn'][i,t]],roles[d['sem'][i,t]],addr(j),roles[u],addr(b) if u else '-',roles[r[i,t]],addr(h[i,t]) if nz[i,t] else '-'])
        ops=['out']+(['swapSem','swapR','swapP'] if g in ['attr','voice','extra','coord'] else [])+(['forceP'] if g=='attr' else ['local'] if g=='nest' else [])
        for key in ops:item['decoded'][key]=graphstr(key)
        reps.append(item)
    for g,key,j in [('voice','voice',0),('voice','voice',1),('attr',None,0),('coord','fmt',2),('nest','depth',2),('extra','voice',0),('extra','voice',1),('en',None,0),('zh',None,0)]:
        m=group==g
        if key:m&=meta(key)==j
        examples.append(ix[m][0])
        fail=ix[m&~(hit['out']|~nz).all(1)]
        if len(fail):examples.append(fail[0])
table('Natural UD','arm|lang|role|raw P|head|edge recall|edge precision|edge + both words|graph|word|unseen word',stats)
table('Controlled and extra','arm|task|focus|focus + words|graph|active or shallow or fmt0 or attr P|passive or deep or fmt1|paired or deep P or fmt2|paired + words or deep local graph',ctrl)
table('Edits','arm|task|op|eligible|changed|both correct|clean|clean + focus words',ed)
table('Decoder interventions','arm|set|normal|zero C|zero R|uniform P|zero free|free only R|local P|reversal correctness changes|reversal output changes',abl)
json.dump(reps,open('translations.json','w'),ensure_ascii=False,indent=1)
sys.stdout=open('EXAMPLES.md','w')
print('# F9001 first examples and first focus-set positive edge failures by stratum\n\nInput shown pretokenized. Addresses are one-based. R columns are auxiliary probes. P is the predicted top target, not the final decoder address. Extra references cover three rows only. Edited rows are selected from reference positions. Arrows below use retrieved C words.')
for i in dict.fromkeys(examples):
    b=reps[i]
    table(b['id']+' — '+b['text'],'row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head',b['rows'])
    for k,v in b['decoded'].items():print('\n**'+k+'** '+v)
