import re,json,random,collections
from pathlib import Path
from tokenizers import Tokenizer
from itertools import combinations
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
rng=random.Random(9300)
roles='OTHER ROOT AGENT PATIENT ATTR MOD CLAUSE NEG'.split()
func={'case','det','mark','aux','cop','clf','fixed','flat','compound','goeswith'}
def read(lang,split):
    path=Path('../concept_v75_80/raw/'+lang+('_train' if split=='train' else '')+'.conllu')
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
        yield dict(w=w,r=r,h=h,ids=ids,spans=spans,lang=lang,sid=sid,complex=complex_,edits=edits,B=[int(i in a1) for i in range(n)],C=[int(i in a2) for i in range(n)])
d=dict(train=[],test=[],roles=roles)
used=set()
for split in ('train','test'):
    for lang in ('en','zh'):
        pool=list(read(lang,split));rng.shuffle(pool)
        n=0;ct=collections.Counter()
        for a in pool:
            key=''.join(a['w']).casefold()
            if key in used:continue
            if split=='test' and not a['complex'] and not a['edits']:continue
            used.add(key)
            d[split].append(a);n+=1
            ct.update(a['edits'].keys());ct['complex']+=a['complex']
            if split=='train' and n==1600:break
        print(split,lang,n,ct)
rng.shuffle(d['train'])
json.dump(d,open('data.json','w'),ensure_ascii=False)
