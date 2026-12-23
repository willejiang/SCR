# Post-hoc same-item traces and separation of R address-key effects.
exec(open('score.py').read().split('stats=[]')[0])
results=[];pool=[];details=[];lines=[]
for seed in (9101,9102):
    data={k:load(k+str(seed)) for k in arms}
    for k,t in data.items():
        for op in ('R','P'):
            n=ok=fixed=exact=0
            for i,a in enumerate(rows):
                if op not in a['edits']:continue
                x,y=a['edits'][op];g=gold(a);size=len(a['w'])
                e=edge(t['out'][i,:size]);after=edge(t[op][i,:size])
                if e.get(x)!=g[x] or e.get(y)!=g[y]:continue
                n+=1
                goal=e.copy();goal[x],goal[y]=goal[y],goal[x]
                ok+=after==goal
                if op=='R':
                    # Exact decoder factorization: role logits from swapped R; addresses from original R and P
                    iso={j:(r,int(t['out'][i,j,1])) for j,(r,h) in after.items()}
                    fixed+=iso==goal
                if after==goal and all(list(t['lex'][i,j][t['lex'][i,j]>=0])==[a['ids'][s] for s in a['spans'][j]] for j in (x,y,g[x][1],g[y][1])):exact+=1
            results.append([k+str(seed),op,n,ok,exact,fixed if op=='R' else '-'])
    for i,a in enumerate(rows):
        if not a['edits']:continue
        g=gold(a);w=a['w'];n=len(w)
        b={'seed':seed,'sid':a['sid'],'text':' '.join(w),'edits':a['edits'],'reference':g}
        for k,t in data.items():
            m=t['merge'][i];e=edge(t['out'][i,:n])
            words=[decode(q) for q in t['lex'][i,:n]]
            chunks=[' '.join(words[j:j+1+int(m[j])]) for j in range(n) if j==parent(m,j)]
            b[k]=dict(chunks=chunks,words=words,base=e)
            for op in a['edits']:b[k][op]=edge(t[op][i,:n])
        lines.append(b)
        if not a['complex'] or seed!=9101:continue
        for op,(x,y) in a['edits'].items():
            if not all(b[k]['base'].get(j)==g[j] for k in arms for j in (x,y)):continue
            def clean(k):
                target=b[k]['base'].copy();target[x],target[y]=target[y],target[x]
                return target==b[k][op]
            hits=sum(b[k]['words'][j]==w[j] for k in arms for j in range(n))
            focus=all(b[k]['words'][j]==w[j] for j in [x,y,g[x][1],g[y][1]] for k in arms)
            pool.append((a['lang'],op,focus,len(set(clean(k) for k in arms)),hits/(4*n),-n,i,b))
json.dump(lines,open('traces.json','w'),ensure_ascii=False)
print('# Post-hoc diagnostics. Keys fixed is analytic recombination of predicted roles and unchanged addresses, not a new training run.')
table('All initially correct edit pairs','model|op|eligible|clean|clean+words|keys fixed',results)
for lang in ['en','zh']:
    for op in ['R','P']:
        opts=[v for v in pool if v[0]==lang and v[1]==op]
        if not opts:continue
        *_,i,b=max(opts,key=lambda t:t[2:7])
        x,y=b['edits'][op]
        print('\n##',b['sid'],op,x+1,y+1,'\n\n',b['text'])
        for k in arms:
            print('\n',k,' | '.join(b[k]['chunks']))
            w=b[k]['words']
            def show(e,j):
                if j not in e:return '–'
                r,h=e[j];return roles[r]+'→'+w[h]+'('+str(h+1)+')'
            e=b[k]['base'];ch=b[k][op]
            print('\nBase',' / '.join(w[j]+' '+show(e,j) for j in e))
            print('\nDelta',' / '.join(w[j]+' '+show(e,j)+' ⇒ '+show(ch,j) for j in range(len(w)) if ch.get(j)!=e.get(j)) or 'none')
