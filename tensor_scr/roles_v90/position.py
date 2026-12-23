# Post hoc diagnostic, fit counts on train only. No tag, word or segment is given to the lookup.
import json,collections
d=json.load(open('data.json'))
lookup=collections.defaultdict(collections.Counter)
for a in d['train']:
    for j,e in enumerate(zip(a['r'],a['h'])):lookup[len(a['w']),j][e]+=1
for g in ('en','zh','attr','coord','voice','extra','nest1','nest2'):
    items=[a for a in d['test'] if (a['lang'] if a['tag']=='ud' else 'nest'+str(a['depth']) if a['tag']=='nest' else a['tag'])==g]
    hits=[];exact=[];focus=[];illegal=0
    for a in items:
        n=len(a['w'])
        def pred(j):
            c=lookup[n,j]
            return c.most_common(1)[0][0] if c else (0,j)
        y=[pred(j)==e for j,e in enumerate(zip(a['r'],a['h']))]
        hits.extend(v for v,r in zip(y,a['r']) if r)
        exact.append(all(y))
        if 'focus' in a:focus.append(all(y[j] for j in a['focus']))
        illegal+=sum(r and a['z'][h]>a['z'][j] for j,(r,h) in enumerate(zip(a['r'],a['h'])))
    print(g,'edges',sum(hits),len(hits),'graph',sum(exact) if g!='extra' else '-',len(items),'focus',sum(focus),len(focus),'forward links',illegal)
    if g in ('voice','extra'):print('both',sum(a and b for a,b in zip(focus[::2],focus[1::2])))
