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




prior=json.load(open('../locate_v95/data.json'))
def key(a):return ''.join(a['w']).casefold()
used={key(a) for a in prior['train']+prior['test']+json.load(open('../key_v94/data.json'))['test']+json.load(open('../grain_v93/data.json'))['test']}
d=dict(train=prior['train'],roles=roles,test=[])
for lang in ('en','zh'):
    allrows=[]
    for a in read(lang,'dev'):
        if key(a) in used or (lang=='zh' and not a['sid'].endswith('_ori')):continue
        if not any(t in [2,3,4] for t in a['r']):continue
        used.add(key(a))
        for op in 'RP':a[op]=a['edits'].get(op,[-1,-1])
        allrows.append(a)
    random.Random(10001).shuffle(allrows)
    print(lang,len(allrows));d['test']+=allrows[:400]
json.dump(d,open('data.json','w'),ensure_ascii=False)
