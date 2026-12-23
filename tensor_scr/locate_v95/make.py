import re,json,random,collections
from pathlib import Path
from tokenizers import Tokenizer
from itertools import combinations
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
rng=random.Random(9300)
roles='OTHER ROOT AGENT PATIENT ATTR MOD CLAUSE NEG'.split()
func={'case','det','mark','aux','cop','clf','fixed','flat','compound','goeswith'}
def read(lang,split):
    path=Path(lang+'_dev.conllu')
    for b in path.read_text().split('\n\n'):
        ls=[l.split('\t') for l in b.splitlines() if re.match(r'^\d+\t',l)]
        n=len(ls)
        if not 10<=n<=30:continue
        sid=re.search('^# sent_id = (.+)$',b,re.M)[1]
        w=[a[1] for a in ls];r=[];h=[];a1=[];a2=[];spans=[];ids=[]
        for i,l in enumerate(ls):
            t=w[i];d=l[7];head=int(l[6])-1
            u=d.split(':')[0]
            role=0
            if u=='root':role=1
            elif u=='nsubj':role=3 if 'pass' in d else 2
            elif d=='obl:agent':role=2
            elif u=='obj':role=3
            elif u in ('amod','nummod'):role=4
            elif u=='advmod':role=7 if t.lower() in ['not',"n't",'never','不','未','沒有','無'] else 5
            elif u in ('ccomp','xcomp','advcl','acl','csubj'):role=6
            r.append(role);h.append(head if role and head>=0 else i)
            if head>=0 and abs(i-head)==1:
                if u in func|{'amod','nummod','nmod','advmod','appos','obl'}:a1.append(min(i,head))
                if u in func:a2.append(min(i,head))
            pieces=tok.encode((' ' if i and lang=='en' else '')+t).ids
            spans.append(list(range(len(ids),len(ids)+len(pieces))));ids+=pieces
        if min(map(len,spans))==0 or max(map(len,spans))>12 or len(ids)>90:continue
        edits={}
        for i,j in combinations(range(n),2):
            if {r[i],r[j]}=={2,3} and h[i]==h[j]:edits.setdefault('R',[i,j])
            if r[i]==r[j]==4 and h[i]!=h[j] and len({w[i],w[j],w[h[i]],w[h[j]]})==4:edits.setdefault('P',[i,j])
        if sum(t>0 for t in r)<4:continue
        complex_=6 in r or any(l[7].startswith('conj') for l in ls) or any(l[7].startswith('parataxis') for l in ls)
        yield dict(pos=[l[3] for l in ls],w=w,r=r,h=h,ids=ids,spans=spans,lang=lang,sid=sid,complex=complex_,edits=edits,B=[int(i in a1) for i in range(n)],C=[int(i in a2) for i in range(n)])



prior=json.load(open('../key_v94/data.json'))
d=dict(train=prior['train'],test=[],roles=roles)
def key(a):return ''.join(a['w']).casefold()
used={key(a) for a in prior['train']+prior['test']+json.load(open('../grain_v93/data.json'))['test']}
rng.seed(9501)
for lang in ('en','zh'):
    rows=[]
    for a in read(lang,'test'):
        if key(a) in used:continue
        used.add(key(a))
        w=a['w'];pos=a['pos'];qs=[]
        for i,(r,h) in enumerate(zip(a['r'],a['h'])):
            if r not in (2,3,4) or w.count(w[i])!=1 or w.count(w[h])!=1:continue
            if pos[h]!=('NOUN' if r==4 else 'VERB'):continue
            alt=[j for j in range(len(w)) if j not in (h,i) and pos[j]==pos[h] and w.count(w[j])==1]
            if alt:qs.append([i,h,rng.choice(alt)])
        if not qs:continue
        i,h,j=a['q']=rng.choice(qs)
        for op in 'RP':a[op]=a['edits'].get(op,[-1,-1])
        def prompt(x,y):
            if lang=='zh':
                s=''.join(w)+'\n「'+w[i]+'」'+('修飾哪個名詞？' if a['r'][i]==4 else '直接作哪個動詞的主語或賓語？')+'只答A或B。'
            else:
                s=' '.join(w)+'\nFor "'+w[i]+'", '+('which noun does it directly modify?' if a['r'][i]==4 else 'which verb is it directly the subject or object of?')+' Answer only A or B.'
            return tok.encode('<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\n'+s+'\nA. '+w[x]+'\nB. '+w[y]+'<|im_end|>\n<|im_start|>assistant\n').ids
        a['native']=[prompt(h,j),prompt(j,h)]
        rows.append(a)
    rng.shuffle(rows)
    for n,a in enumerate(rows):
        a['panel']=[95,95,95,96,97,98,99][n%7]
    print(lang,len(rows));d['test']+=rows
json.dump(d,open('data.json','w'),ensure_ascii=False)
