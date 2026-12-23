import json,sys,numpy as np
from tokenizers import Tokenizer
from pathlib import Path
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
raw=json.load(open('data.json'));rows=raw['test'];roles=raw['roles']
root=Path(sys.argv[1])/'artifacts'
def edge(t):
    return {i:(int(r),int(p)) for i,(r,p) in enumerate(t) if r}
def show(e,w):
    return ' / '.join(f'{w[j]}({j+1}) {roles[r]}→{w[p]}({p+1})' for j,(r,p) in e.items())
def word(v):
    seq=[int(x) for x in v if x>=0]
    if any(tok.id_to_token(i) is None for i in seq):return '⟨invalid⟩'
    return tok.decode(seq,skip_special_tokens=False).strip().replace('\n','↵').replace('|','¦') or '⟨space⟩'
report=Path('RESULTS.md').read_text()
lines=[];pool={};fixed=[]
for lang in ('en','zh'):
    for op in 'RP':
        fixed.append(next(i for i,a in enumerate(rows) if a['lang']==lang and a['complex'] and op in a['edits']))
        fixed.append(min((i for i,a in enumerate(rows) if a['lang']==lang and a['complex'] and op in a['edits']),key=lambda i:len(rows[i]['w'])))
for seed in (9101,9102):
    for loss in '01':
        data={};count={}
        for arm in 'ABCD':
            name=arm+loss+str(seed)
            with np.load(root/(name+'.npz')) as f:data[arm]=dict(f)
            for op in 'RP':count[arm,op]=np.zeros(6,dtype=int)
        for i,a in enumerate(rows):
            if not a['edits']:continue
            w=a['w'];n=len(w)
            ref={j:(r,a['h'][j]) for j,r in enumerate(a['r']) if r}
            item=dict(id=a['sid'],seed=seed,edit_loss=loss,input=w,reference=ref,edits=a['edits'])
            for arm,v in data.items():
                m=v['merge'][i].astype(bool);t=v['lex'][i,:n]
                ok=[list(p[p>=0])==[a['ids'][s] for s in sp] for p,sp in zip(t,a['spans'])]
                words=[word(p) for p in t];chunks=[[j,j+1] if m[j] else [j] for j in range(n) if j==0 or not m[j-1]]
                e=edge(v['out'][i,:n])
                b=dict(words=words,chunks=chunks,out=e);item[arm]=b
                for op,(x,y) in a['edits'].items():
                    after=edge(v[op][i,:n]);b[op]=after
                    valid=all(e.get(j)==ref[j] for j in [x,y])
                    tgt=e.copy()
                    if valid:tgt[x],tgt[y]=e[y],e[x]
                    both=valid and after.get(x)==tgt[x] and after.get(y)==tgt[y]
                    collateral=valid and any(e.get(j)!=after.get(j) for j in range(n) if j not in (x,y))
                    clean=valid and after==tgt
                    lexical=all(ok[j] for j in (x,y,ref[x][1],ref[y][1]))
                    b[op+'audit']=[valid,clean,lexical]
                    count[arm,op]+=[1,valid,both,collateral,clean,clean and lexical]
            if seed==9101 and loss=='1' and a['complex']:
                pool[i]=item
            lines.append(item)
        for (arm,op),ct in count.items():
            name=arm+loss+str(seed)
            row=next(v.split('|') for v in report.splitlines() if v.startswith('|'+name+'|all|'+op+'|'))
            assert ct.tolist()==[int(row[j]) for j in (4,5,6,7,8,10)],(ct,row)
json.dump(lines,open('edits.json','w'),ensure_ascii=False)
print('# Paired traces, edit training enabled, checkpoint 9101\n\nOrder starts with first complex examples and shortest by source order. Later examples are qualitative selections prioritizing all arms initially correct, exact focus words, contrasts, readable output and short length. Readable addresses are 1-based. JSON uses zero-based indices. C shows decoded, trimmed words. P destination is the result of query–key addressing. Unlabelled members are omitted from edges.')
picked=[]
for lang in ('en','zh'):
    for op in 'RP':
        def rank(i):
            item=pool[i];vals=[item[k][op+'audit'] for k in 'ABCD']
            w=item['input'];n=len(w)
            return (sum(v[0] for v in vals),sum(v[2] for v in vals),len(set(v[1] for v in vals)),sum(item[k]['words'][j]==w[j] for k in 'ABCD' for j in range(n))/(4*n),-n)
        picked.append(max((i for i in pool if rows[i]['lang']==lang and op in rows[i]['edits']),key=rank))
for i in dict.fromkeys(fixed+picked):
    item=pool[i];w=item['input']
    print('\n##',item['id'],'(fixed)' if i in fixed else '(illustrative)','\n\n',' '.join(w))
    print('\nWeak reference',show(item['reference'],w))
    for k in 'ABCD':
        b=item[k];decoded=b['words'];e=b['out']
        print('\n###',k,'\n\nC rows',' | '.join(' '.join(decoded[t] for t in chunk) for chunk in b['chunks']))
        print('\nDecoder',' '.join(decoded),'\n\nEdges',show(e,decoded))
        for op,(x,y) in item['edits'].items():
            after=b[op]
            def r(j,g):
                if j not in g:return '–'
                a,h=g[j];return f'{roles[a]}→{decoded[h]}({h+1})'
            delta=' / '.join(f'{decoded[j]}({j+1}) {r(j,e)} ⇒ {r(j,after)}' for j in range(len(w)) if e.get(j)!=after.get(j))
            print('\nEdit',op,x+1,y+1,delta or 'unchanged','[initial, clean, words]',b[op+'audit'])
