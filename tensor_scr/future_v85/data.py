from pathlib import Path
import json,random,re
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
prev=json.load(open('../language_v83_84/data.json'))
seen={r['sid'] for v in prev.values() for r in v}
out={'train':[],'test':[]}
for lang in ('en','zh'):
    items={}
    for block in Path('../concept_v75_80/raw/'+lang+'_train.conllu').read_text().split('\n\n'):
        text=re.search('^# text = (.+)$',block,re.M);sid=re.search('^# sent_id = (.+)$',block,re.M)
        if not text or not sid or sid[1] in seen:continue
        text=text[1].strip()
        enc=tok.encode(text)
        l=len(enc.ids)
        if not 24<=l<=128:continue
        cut=min(48,l//2)
        while cut>=10 and tok.decode(enc.ids[:cut])!=text[:enc.offsets[cut-1][1]]:cut-=1
        if cut<10:continue
        prefix=tok.decode(enc.ids[:cut])
        if not text.startswith(prefix):continue
        items[prefix]=dict(lang=lang,sid=sid[1],prefix=prefix,ids=enc.ids[:cut],suffix=enc.ids[cut:cut+12])
    group=lambda r:r['sid'].rsplit('-',1)[0] if lang=='en' else int(r['sid'].split('-s')[-1])//40
    pool=list(items.values())
    rng=random.Random(85001);rng.shuffle(pool)
    groups=list(dict.fromkeys(map(group,pool)));rng.shuffle(groups)
    test=[];reserved=set()
    for g in groups:
        reserved.add(g)
        test.extend(r for r in pool if group(r)==g)
        if len(test)>=128:break
    rng.shuffle(test);test=test[:128]
    train=[r for r in pool if group(r) not in reserved][:1024]
    print(lang,len(pool),len(train),len(test),len(reserved))
    assert len(train)==1024 and len(test)==128
    out['train']+=train;out['test']+=test
random.Random(85002).shuffle(out['train'])
assert len(set(x['prefix'] for x in out['train']+out['test']))==2304
json.dump(out,open('data.json','w'),ensure_ascii=False)
