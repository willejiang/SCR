import sys,json,numpy as np
from pathlib import Path
root=Path(sys.argv[1])/'artifacts'
data=json.load(open('data.json'));te=data['test']
word=json.load(open(root/'words.json'))
def flip(s):return '('+','.join(reversed(s[1:-1].split(',')))+')'
for a in te:
    assert len(a['w'])==len(a['spans'])
    if a['tag'] in ['voice','attr','coord']:assert all(a['r'][j]!=0 for j in a['focus'])
paired=[a for a in te if a['tag']=='pair']
assert all(a['focus']==[2] for a in paired)
assert all(a['w'][2]==flip(b['w'][2]) for a,b in zip(paired[::2],paired[1::2]))
lines=Path('RESULTS.md').read_text().splitlines()
print('arm,unique/92,unique_both/46,flash_both/23,ud_en,ud_zh,oldcoord,orderedcoord')
for p in sorted(root.glob('*.npz')):
    with np.load(p) as f:d=dict(f)
    pair={};extra=[];res=[];axes=[];natural={'en':[],'zh':[]}
    for i,a in enumerate(te):
        k=a['tag']
        if k in ['pair','probe']:
            val=a['w'][2];pred=word[d['lex'][i,2]]
            if k=='pair':
                if val in pair:assert pair[val]==pred
                pair[val]=pred
            else:extra.append(val==pred)
        if k=='ud':
            for j,r in enumerate(a['r']):
                if r:natural[a['lang']].append(list(d['out'][i,j])==[r,a['h'][j]])
        if k=='coord':
            axes.append([all(word[d[head][i,j]]==a['w'][j] for j in a['focus'][1:3]) for head in ('old','lex')])
    for k,op in [('voice','swapR'),('voice','swapSem'),('attr','swapP'),('coord','swapR')]:
        n=elig=clean=joint=0
        for i,a in enumerate(te):
            if a['tag']!=k:continue
            def edges(key):return {j:(int(r),int(h)) for j,(r,h) in enumerate(d[key][i,:len(a['w'])]) if r}
            n+=1
            x,y=a['focus'][1:3] if k=='coord' else a['focus'][:2]
            orig=edges('out')
            if any(orig.get(j)!=(a['r'][j],a['h'][j]) for j in (x,y)):continue
            elig+=1
            orig[x],orig[y]=orig[y],orig[x]
            if orig==edges(op):
                clean+=1
                joint+=all(word[d['lex'][i,j]]==a['w'][j] for j in a['focus'])
        assert f'|{p.stem}|{k}|{op}|{elig}|{n}|{clean}|{joint}|' in lines
    print(p.stem,sum(t==s for t,s in pair.items()),sum(pair[t]==t and pair[flip(t)]==flip(t) for t in pair if t<flip(t)),sum(x and y for x,y in zip(extra[12::2],extra[13::2])),*['%d/%d'%(sum(v),len(v)) for v in natural.values()],*np.sum(axes,axis=0),sep=',')
