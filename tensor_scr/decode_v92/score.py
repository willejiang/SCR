import json,sys,numpy as np
from tokenizers import Tokenizer
from pathlib import Path
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
root=Path(sys.argv[1])/'artifacts'
data=json.load(open('data.json'))
te=data['test'];rows=data['graph'];roles=data['roles']
def decode(ids):
    if any(tok.id_to_token(t) is None for t in ids):return '<invalid>'
    return tok.decode(ids,skip_special_tokens=False)
def table(label,cols,lines):
    print('\n## '+label+'\n\n|'+cols+'|\n|'+'---|'*(1+cols.count('|')))
    for line in lines:print('|'+'|'.join(map(str,line))+'|')
def frac(l):return f'{sum(l)}/{len(l)}'
def read(fn):
    with np.load(root/f'{fn}.npz') as f:return dict(f)
def parsed(a):return [int(t) for t in a if t>=0]
def edge(a):return {i:(int(r),int(j)) for i,(r,j) in enumerate(a) if r}
def render(e,w):return ' / '.join(f'{w[i]}[{roles[r]}]→{w[h]}' for i,(r,h) in e.items())
seen={i for a in data['train'] for i in a['ids']}
summ=[];breaks=[];edits=[];allcases=[];examples=[];cases=[]
for seed in [9101,9102]:
    graph=read('graph'+str(seed))
    for k in 'ABCDE':
        key=k+str(seed)
        y=read(key)['pred']
        pred=[parsed(t) for t in y]
        good=[a['ids']==p for a,p in zip(te,pred)]
        full=[key]
        for tag in ['pair','new','en','zh','legacy']:
            ix=[i for i,a in enumerate(te) if a['kind']==tag]
            ok=[good[i] for i in ix]
            full.append(frac(ok))
            if tag in ['pair','new']:full.append(frac([a and b for a,b in zip(ok[::2],ok[1::2])]))
            bins=[[i for i in ix if lo<=len(te[i]['ids'])<=hi] for lo,hi in [(2,3),(4,6),(7,12)]]
            breaks.append([key,tag,frac(ok),frac([len(te[i]['ids'])==len(pred[i]) for i in ix]),frac([a==b for i in ix for a,b in zip(te[i]['ids'],pred[i]+[-1]*12)]),*[frac([good[i] for i in group]) for group in bins],frac([good[i] for i in ix if set(te[i]['ids'])<=seen]),frac([good[i] for i in ix if set(te[i]['ids'])-seen])])
        summ.append(full)
        for i,a in enumerate(te):
            if len(cases)<=i:cases.append(dict(kind=a['kind'],text=a['text'],source=a['sid']))
            cases[i][key]=decode(pred[i])
        off=len(te)
        counts={t:[0]*5 for t in ['voice','attr','coord']}
        for i,a in enumerate(rows):
            tag=a['tag'];p=a['focus'][1:3] if tag=='coord' else a['focus'][:2]
            op='swapP' if tag=='attr' else 'swapR'
            n=len(a['w']);tokens=pred[off:off+n];off+=n
            lex=[decode(u).strip() for u in tokens]
            words=[u==[a['ids'][t] for t in sp] for u,sp in zip(tokens,a['spans'])]
            e=edge(graph['out'][i,:n]);after=edge(graph[op][i,:n])
            original={j:(r,a['h'][j]) for j,r in enumerate(a['r']) if r}
            x,z=p
            expected=original.copy();expected[x],expected[z]=original[z],original[x]
            eligible=all(e.get(j)==original[j] for j in p)
            desired=e.copy()
            if eligible:desired[x],desired[z]=desired[z],desired[x]
            clean=eligible and desired==after
            ct=counts[tag]
            for j,v in enumerate([True,eligible,clean,clean and all(words[t] for t in a['focus']),e==original and after==expected and all(words)]):ct[j]+=int(v)
            if seed==9101 and k in 'BCE' and (i==0 or rows[i-1]['tag']!=tag or i==1):
                probe=[[j+1,w,lex[j],roles[graph['role'][i,j]],int(graph['ptr'][i,j])+1] for j,w in enumerate(a['w'])]
                examples.append((key+' '+a['sid']+' — '+' '.join(a['w']),probe,render(e,lex),op,render(after,lex)))
        assert off==len(y)
        for t,ct in counts.items():edits.append([key,t]+ct)
print('# v92. Counts on the same test set for both frozen checkpoints. No phrase shortlist.')
table('Exact including length','decoder|pairs|both directions|90–99|both directions|EN|ZH|legacy',summ)
table('Length and position diagnostics','decoder|group|exact|length|aligned token|2–3|4–6|7–12|all pieces in training|some unseen pieces',breaks)
table('Local edits','decoder|tag|tested|eligible|clean edges|clean + focus words|full graph + all words',edits)
json.dump(cases,open('outputs.json','w'),ensure_ascii=False,indent=1)
sys.stdout=open('EXAMPLES.md','w')
print('# v92 actual outputs, seed 9101. Leading spaces hidden. R and P before graph readout. Invalid vocabulary rows flagged.')
ix=[]
for tag in ['pair','new','en','zh','legacy']:
    sub=[a for a in cases if a['kind']==tag]
    ix+=sub[:10 if tag=='legacy' else 4]
    for good in [True,False]:
        a=next((b for b in sub if (b['text']==b['B9101'])==good),None)
        if a and a not in ix:ix.append(a)
table('First cases and first B successes and failures','kind|input|A|B|C|D|E',[[a['kind']]+[a[n].strip().replace('|','\\|') for n in ['text']+[k+'9101' for k in 'ABCDE']] for a in ix])
for title,probe,base,op,edit in examples:
    table(title,'row|input|decoded C|R probe|P top row',probe)
    print('\nBefore  '+base+'\n\n'+op+'  '+edit)
