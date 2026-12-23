import json,random,collections,re
from pathlib import Path
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
rng=random.Random(9200)
prior=json.load(open('../content_v91/data.json'))
past=prior['train']+prior['test']
older=json.load(open('../roles_v90/data.json'))
past+=older['train']+older['test']
used={tuple(a['w']) for a in past}
# Reuse v91's exact word/token and template functions, changing the seed.
src=Path('../content_v91/data.py').read_text()
exec(src[src.index('def row'):src.index('train=[]')])
exec(src[src.index('names='):src.index('prior=')].replace('911000','921000'))
graph=[]
for task in ['voice','attr','coord']:
    n=0
    for j in range(2000):
        b=gen('test',task,j)
        if any(tuple(a['w']) in used for a in b):continue
        graph+=b;n+=1;used.update(tuple(a['w']) for a in b)
        if n==64:break
    assert n==64
def encode(t):return tok.encode(t).ids
training={};test=[]
def add(t,kind):
    it=encode(t)
    if len(it)<=12:training[t]=dict(text=t,ids=it,kind=kind)
def hold(t,kind,sid=''):
    ids=encode(t);assert len(ids)<=12
    test.append(dict(text=t,ids=ids,kind=kind,sid=sid))
for a in prior['train']:
    for j,w in enumerate(a['w']):
        if a['tag']=='pack' and j==2:continue
        t=(' ' if j and a['lang']=='en' else '')+w
        add(t,'word')
exclude={t.strip().casefold() for a in past for t in a['w']}
for lang in ['en','zh']:
    sep=' ' if lang=='en' else ''
    def group(s):return s.rsplit('-',1)[0] if lang=='en' else int(s.split('-s')[-1])//40
    avoid={group(a['sid']) for a in prior['train']+prior['test'] if a['tag']=='ud' and a['lang']==lang}
    priorids={a['sid'] for a in past if a['tag']=='ud'}
    pool=[]
    for block in Path('../concept_v75_80/raw/'+lang+'_train.conllu').read_text().split('\n\n'):
        lines=[l.split('\t') for l in block.splitlines() if re.match(r'^\d+\t',l)]
        if not lines:continue
        s=re.search('^# sent_id = (.+)$',block,re.M)[1]
        words={int(l[0]):l[1] for l in lines}
        deps=collections.defaultdict(list)
        for l in lines:deps[int(l[6])].append(int(l[0]))
        def sub(i):return [i]+[k for j in deps[i] for k in sub(j)]
        for l in lines:
            if l[3] not in ['NOUN','PROPN','VERB','ADJ']:continue
            js=sorted(sub(int(l[0])))
            if 2<=len(js)<=6 and js[-1]-js[0]+1==len(js) and all(re.search(r'\w',words[j]) for j in js):
                t=sep+sep.join(words[j] for j in js)
                if 2<=len(encode(t))<=12:pool.append((t,s))
    rng.shuffle(pool)
    chosen=set();sent=set();blocked=set()
    for t,s in pool:
        if (lang=='zh' and len(blocked)>=15 and group(s) not in blocked) or (lang=='en' and group(s) in avoid) or s in priorids or s in sent or t.strip().casefold() in exclude|chosen:continue
        chosen.add(t.strip().casefold());sent.add(s);blocked.add(group(s));hold(t,lang,s)
        if len(sent)==160:break
    assert len(sent)==160
    ct=0
    for t,s in pool:
        if group(s) in blocked or t in training or t.strip().casefold() in chosen:continue
        add(t,'phrase_'+lang);ct+=1
        if ct==4000:break
    print(lang,len(pool),len(blocked),ct)
oldpairs={s.strip() for a in past for s in a['w'] if s.startswith('(')}
def fmt(x,y):return f' ({x},{y})'
for kind,nums in [('pair',range(10,90)),('new',range(90,100))]:
    pairs=[(x,y) for x in nums for y in nums if x<y and not {fmt(x,y).strip(),fmt(y,x).strip()}&oldpairs]
    rng.shuffle(pairs)
    for x,y in pairs[:min(128,len(pairs))]:
        hold(fmt(x,y),kind);hold(fmt(y,x),kind)
    if kind=='pair':
        for x,y in pairs[128:1128]:add(fmt(x,y),'coord');add(fmt(y,x),'coord')
for n in range(10,90):add(' '+str(n),'word')
for t in [' (12,34)',' (34,12)',' 15',' 51',' 4 kg',' 40 kg',' New York',' York New',' red box',' blue box']:hold(t,'legacy')
for a in test:
    if a['kind']!='legacy':assert a['text'] not in training
assert len({a['text'] for a in test})==len(test)
print(collections.Counter(a['kind'] for a in training.values()),collections.Counter(a['kind'] for a in test))
print('held-out values at row level', [j for j in range(90,100) if ' '+str(j) in training])
json.dump(dict(train=list(training.values()),test=test,graph=graph,roles=prior['roles'],syn=prior['syn']),open('data.json','w'),ensure_ascii=False)

