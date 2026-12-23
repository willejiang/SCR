import re,json,random,collections
from pathlib import Path
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
roles='OTHER PRED AGENT PATIENT ATTR MOD CLAUSE GOAL X Y'.split()
syn='OTHER ROOT SUBJ OBJ ATTR ADV COMP'.split()
def row(tag,sid,w,r,h,y,seg=None,lang='en',**kw):
    assert len(w)==len(r)==len(h)==len(y)<=48 and max(h)<len(w)
    ids=[];spans=[]
    for j,t in enumerate(w):
        a=tok.encode((' ' if j and lang=='en' else '')+t).ids
        if not a:return None
        spans.append(list(range(len(ids),len(ids)+len(a))))
        ids+=a
    return dict(tag=tag,sid=sid,w=w,r=r,h=h,y=y,z=seg or [0]*len(w),lang=lang,ids=ids,spans=spans,**kw)
train=[];test=[]
for lang in ('en','zh'):
    pool=[]
    for block in Path('../concept_v75_80/raw/'+lang+'_train.conllu').read_text().split('\n\n'):
        lines=[l.split('\t') for l in block.splitlines() if re.match(r'^\d+\t',l)]
        if not 6<=len(lines)<=30:continue
        sid=re.search('^# sent_id = (.+)$',block,re.M)[1]
        w=[l[1] for l in lines]
        if len(set(w))<5:continue
        r=[];h=[];y=[];seg=[];g=0
        for i,l in enumerate(lines):
            if i and w[i].lower() in ('that','because','although','如果','因為','但是','雖然') and g<3:g+=1
            seg.append(g)
            d=l[7];k=int(l[6])-1
            rel,sy=0,0
            if d=='root':rel,sy=1,1
            elif d.startswith('nsubj'):rel,sy=(3 if 'pass' in d else 2),2
            elif d=='obj':rel,sy=3,3
            elif d in ('amod','nummod'):rel,sy=4,4
            elif d=='advmod':rel,sy=5,5
            elif d in ('ccomp','xcomp','advcl','acl','acl:relcl'):rel,sy=6,6
            elif d=='obl:agent':rel,sy=2,5
            r.append(rel);y.append(sy);h.append(i if k<0 or not rel else k)
        if sum(i>0 for i in r)<3:continue
        a=row('ud',sid,w,r,h,y,seg,lang)
        if a and max(map(len,a["spans"]))<=12 and len(a['ids'])<=90:pool.append(a)
    # reserve fresh IDs versus recent rounds; separate document/buckets inside this trial
    excluded=set()
    for src in ['language_v83_84','future_v85','queries_v86','bridge_v87','planner_v88','compare_v89','roles_v90']:
        for v in json.load(open('../'+src+'/data.json')).values():excluded.update(a['sid'] for a in v if isinstance(a,dict))
    group=lambda a:a['sid'].rsplit('-',1)[0] if lang=='en' else int(a['sid'].split('-s')[-1])//40
    rng=random.Random(9120);rng.shuffle(pool)
    seen=set();pool=[a for a in pool if tuple(a['w']) not in seen and not seen.add(tuple(a['w']))]
    eligible=[a for a in pool if a['sid'] not in excluded]
    hold=[];locked=set()
    for a in eligible:
        if group(a) in locked:continue
        locked.add(group(a))
        hold.extend(b for b in eligible if group(b)==group(a))
        if len(hold)>=120:break
    rng.shuffle(hold)
    fit=[a for a in pool if group(a) not in locked][:600]
    print(lang,len(pool),len(eligible),len(locked),len(fit),len(hold))
    assert len(fit)==600 and len(hold)>=120
    train.extend(fit);test.extend(hold[:120])
names='Mia Bob Alice Daniel Emma Jack Leo Anna Lucy Tom Jay Max Sara Zoe Peter Mary Nora Evan Sam May'.split()
adj='blue red green yellow black white silver orange purple pink golden brown'.split()
obj='box ball cup hat bag book plate bowl lamp car bottle chair'.split()
verbs='helped called followed thanked pushed visited greeted warned'.split()
def gen(split,k,idx):
    training=split=='train'
    rng=random.Random(911000+idx+10000*['voice','attr','coord','nest'].index(k)+100000*(not training))
    a,b,c,d=rng.sample(names,4);v=rng.choice(verbs)
    def build(words,labels,focus,seg=None,mode='',**kw):
        w=words.split();n=len(w);r=[0]*n;h=list(range(n));s=[0]*n
        for i,rr,j,ss in labels:r[i]=rr;h[i]=j;s[i]=ss
        return row(k,split+k+str(idx)+mode,w,r,h,s,seg,focus=focus,**kw)
    if k=='voice':
        adv=rng.choice(['quietly','quickly','calmly','politely'])
        x=build(f'{a} {adv} {v} {b} .',[(0,2,2,2),(1,5,2,5),(2,1,2,1),(3,3,2,3)],[0,3,2],mode='act',voice=0)
        y=build(f'{b} was {adv} {v} by {a} .',[(0,3,3,2),(2,5,3,5),(3,1,3,1),(5,2,3,5)],[5,0,3],mode='pass',voice=1)
        return [x,y]
    if k=='attr':
        # held-out combinations for both nouns
        i,j=rng.sample(range(12),2)
        choices=lambda t:[n for n in range(12) if ((n-t)%4==0)!=training]
        l=rng.choice(choices(i));m=rng.choice([u for u in choices(j) if u!=l])
        if idx%2:
            return [build(f'{a} painted the {obj[l]} {adj[i]} and the {obj[m]} {adj[j]} .',[(0,2,1,2),(1,1,1,1),(4,4,3,6),(3,3,1,3),(8,4,7,6),(7,3,1,3)],[4,8,3,7])]
        return [build(f'{a} placed the {adj[i]} {obj[l]} beside the {adj[j]} {obj[m]} .',[(0,2,1,2),(1,1,1,1),(3,4,4,4),(4,3,1,3),(7,4,8,4),(8,5,1,5)],[3,7,4,8])]
    if k=='coord':
        # same digit inventory, held out pairs
        x,y=rng.sample(range(10,90),2)
        while ((x+y)%4==0)==training or x==y:y=rng.randrange(10,90)
        tagged=idx%3!=0
        rev=idx%3==2
        labels=[(0,2,1,2),(1,1,1,1),(3,3,1,3),(5,7,1,5)]
        if tagged:
            text=f'y = {y} , x = {x}' if rev else f'x = {x} , y = {y}'
            u,v=(13,9) if rev else (9,13)
        else:text=f'{x} , {y}';u,v=7,9
        labels.extend([(u,8,5,6),(v,9,5,6)])
        return [build(f'{a} moved the {rng.choice(obj)} to point ( {text} ) .',labels,[5,u,v,3],fmt=idx%3)]
    depth=1 if training or idx%2==0 else 2
    w=[a,('said' if depth==2 or idx%4<2 else 'believed'),'that'];labels=[(0,2,1,2),(1,1,1,1)];seg=[0]*3
    if depth==2:
        w.extend([d,'believed','that']);labels.extend([(3,2,4,2),(4,6,1,6)]);seg.extend([1]*3)
    j=len(w);w.extend([b,v,c,'.']);seg.extend([depth]*4)
    labels.extend([(j,2,j+1,2),(j+1,6,j-2,6),(j+2,3,j+1,3)])
    return [build(' '.join(w),labels,[j+1,j,j+2],seg,depth=depth)]

prior=json.load(open('../roles_v90/data.json'))
used={tuple(a['w']) for split in prior.values() if isinstance(split[0],dict) for a in split}
for k in ['voice','attr','coord','nest']:
    for i in range(320):train.extend(gen('train',k,i))
    used.update(tuple(a['w']) for a in train)
    n=0
    for i in range(2000):
        vals=gen('test',k,i)
        if any(tuple(a['w']) in used for a in vals):continue
        test.extend(vals);n+=1;used.update(tuple(a['w']) for a in vals)
        if n==96:break
    assert n==96
def phrase(t,tag,i):
    return row(tag,tag+str(i),['They','recorded',t,'.'],[2,1,3,0],[1,1,1,3],[2,1,3,0],focus=[2])
def pack(t):return tok.encode(' '+t).ids
rng=random.Random(917)
pairs=[('15','51'),('41','14'),('4 kg','40 kg'),('(12,34)','(34,12)'),('New York','York New'),('red box','blue box')]
for line in open('flash_pairs.txt',encoding='utf-8-sig'):
    a,b=json.loads(line)
    if sorted(pack(a))==sorted(pack(b)):pairs.append((a,b))
for i,(a,b) in enumerate(pairs):
    for j,t in enumerate((a,b)):test.append(phrase(t,'probe',i*2+j))
for i in range(48):
    u,v=rng.sample(range(10,90),2)
    while (u+v)%4!=0 or {u,v}=={12,34}:u,v=rng.sample(range(10,90),2)
    for j,t in enumerate((f'({u},{v})',f'({v},{u})')):test.append(phrase(t,'pair',2*i+j))
for i in range(400):
    u,v=rng.sample(range(10,90),2)
    while (u+v)%4==0 or {u,v}=={12,34}:u,v=rng.sample(range(10,90),2)
    t=[f'({u},{v})',str(rng.choice([n for n in range(1,90) if n not in [4,40]]))+' kg',rng.choice(adj)+' '+rng.choice(obj),rng.choice(names)+' '+rng.choice(verbs)+' '+rng.choice(names)][i%4]
    if t in ['red box','blue box']:t='orange bowl'
    train.append(phrase(t,'pack',i))
random.Random(9111).shuffle(train)
assert not {tuple(a['w']) for a in train}&{tuple(a['w']) for a in test}
assert all(tuple(a['w']) not in used or a['tag'] in ['voice','attr','nest','coord'] for a in test)
assert max(len(p) for a in train+test for p in a['spans'])<=12
print(len(train),len(test),collections.Counter(a['tag'] for a in test))
json.dump(dict(train=train,test=test,roles=roles,syn=syn),open('data.json','w'),ensure_ascii=False)
