import json,random,re
from pathlib import Path
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
def read(lang):
    path=Path('../concept_v75_80/raw')/(lang+'_train.conllu')
    for s in path.read_text().split('\n\n'):
        x=re.search(r'^# text = (.+)$',s,re.M); sid=re.search(r'^# sent_id = (.+)$',s,re.M)
        if not x or not sid:continue
        text=x[1];rows=[r.split('\t') for r in s.splitlines() if re.match('^[0-9]+\t',r)]
        off=0;words=[]
        for r in rows:
            i=text.find(r[1],off)
            if i<0:break
            off=i+len(r[1]);words.append((i,off))
        if len(words)!=len(rows):continue
        # Cut at a word boundary close to 60%, independent of the arc.
        j=int(len(rows)*.60)
        if j<5:continue
        prefix=text[:words[j-1][1]]
        enc=tok.encode(prefix)
        if not 8<=len(enc.ids)<=56:continue
        suffix=tok.encode(text[len(prefix):]).ids
        if len(suffix)<8:continue
        pairs=[]
        for i,r in enumerate(rows[:j]):
            h=int(r[6])-1
            if 0<=h<j and r[7].split(':')[0] in ('nsubj','obj') and rows[h][3]=='VERB':
                pairs.append((max(i,h),i,h,r[7]))
        if not pairs:continue
        _,i,h,rel=max(pairs)
        spans=[]
        for lo,hi in words[:j]:
            idx=[p for p,(a,b) in enumerate(enc.offsets) if b>lo and a<hi]
            if not idx:break
            spans.append(idx)
        if len(spans)!=j or len(spans)>48:continue
        yield dict(lang=lang,sid=sid[1],prefix=prefix,ids=enc.ids,suffix=suffix[:8],words=[r[1] for r in rows[:j]],spans=spans,gold=[0,i+1,h+1],rel=rel)
out={'train':[],'test':[]}
for lang in ['en','zh']:
    pool=list({r['prefix']:r for r in read(lang)}.values())
    print(lang,len(pool))
    random.Random(8384).shuffle(pool)
    # Separate English documents, contiguous Chinese source-sequence blocks
    group=lambda r:r['sid'].rsplit('-',1)[0] if lang=='en' else int(r['sid'].split('-s')[-1])//40
    test=pool[:48];groups=set(map(group,test))
    train=[r for r in pool if group(r) not in groups][:512]
    print(len(train),len(test),len(groups))
    assert len(test)==48 and len(train)==512
    out['train']+=train;out['test']+=test
random.Random(8385).shuffle(out['train'])
json.dump(out,open('data.json','w'),ensure_ascii=False)
