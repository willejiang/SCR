import json,collections,hashlib
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
d=json.load(open('data.json'))
tr,te=d['train'],d['test']
for t in ['(15, 41)','(y = 15, x = 41)','(12,34)','4 kg','(12,34) → (34,12)','坐标是（15，41）。']:
    print(t,[tok.decode([x]) for x in tok.encode(t).ids])
def ids(a,j):return tuple(a['ids'][t] for t in a['spans'][j])
by=collections.defaultdict(set)
for a in tr+te:
    for j,w in enumerate(a['w']):by[ids(a,j)].add(w)
print('word aliasing',sum(len(v)>1 for v in by.values()))
for tag in ['voice','attr','coord','pair','probe','ud','nest']:
    tt=[a for a in te if a['tag']==tag]
    print(tag,len(tt),len(set(tuple(a['w']) for a in tt)))
    if tag in ('coord','pair','probe'):
        keys=[ids(a,j) for a in tt for j in (a['focus'][1:3] if tag=='coord' else a['focus'])]
        counter=collections.defaultdict(collections.Counter)
        for key in keys:counter[tuple(sorted(key))][key]+=1
        print('best possible exactly order-blind',sum(max(c.values()) for c in counter.values()),'/',len(keys))
        if tag=='pair':assert all(sorted(a)==sorted(b) for a,b in zip(keys[::2],keys[1::2]))
        if tag=='probe':
            for a,b in zip(tt[::2],tt[1::2]):
                print(a['w'][2],b['w'][2],sorted(ids(a,2))==sorted(ids(b,2)))
v90=json.load(open('../roles_v90/data.json'))
for key in [lambda a:tuple(a['w']),lambda a:''.join(a['w']).lower()]:
    print('overlap current',len(set(map(key,tr))&set(map(key,te))),'prior',len(set(map(key,te))&set(map(key,v90['test']+v90['train']))))
for lang in ('en','zh'):
    def buckets(rows):
        return {a['sid'].rsplit('-',1)[0] if lang=='en' else int(a['sid'].split('-s')[-1])//40 for a in rows if a['tag']=='ud' and a['lang']==lang}
    assert not buckets(tr)&buckets(te)
    print(lang,len(buckets(te)))
