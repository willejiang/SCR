from inverse import *
tab=vocab()
print('n',len(rows),'native',pct(native),pct(native.all(1)))
def word(x):return tok.decode(x[x>=0].tolist()).strip()
result={};joint={}
for k in 'CDE':
    x,y,old=get(k);new=decode(x,old,tab)
    # Matched CPU readout
    valid=torch.arange(12)[None,:]<=reader.length(x).argmax(1)[:,None]
    cpu=torch.full_like(y,-1)
    cpu[valid]=top(reader(x)[valid],F.normalize(q.e[:,:128],dim=1).half().float())
    print('GPU vs CPU word agreement',int((cpu==old).all(1).sum()),'of',len(old))
    check(k,x,y,cpu,new)
    result[k]=new
    ok=(new==y).all(1).reshape(-1,2).all(1).numpy()
    a=m[k];joint[k]=a['both']&ok
    print('paired delta vs GPU',ci(joint[k]*1-a['joint']*1))
    print('both wrong,role wrong only,head wrong only,lex only,correct',*[int(g.sum()) for g in (~a['role']&~a['head'],~a['role']&a['head'],a['role']&~a['head'],a['both']&~ok,joint[k])])
    for mask in [lang=='en',lang=='zh',far]:
        print(int(mask.sum()),'joint',int(joint[k][mask].sum()),'both',int(a['both'][mask].sum()))
    for op in 'RP':
        count=hit=0
        for n,row in enumerate(rows):
            u,v=row[op]
            if u<0:continue
            b=z[k]['out'][n].copy()
            l=len(row['w'])
            if not np.array_equal(b[[u,v]],np.array([row['r'],row['h']]).T[[u,v]]):continue
            count+=1;axis=int(op=='P')
            b[[u,v],axis]=b[[v,u],axis]
            hit+=int(np.array_equal(b[:l],z[k][op][n,:l]))
        print('conditional',op,hit,count)
for k in 'DE':print(k,'joint vs C',ci(joint[k]*1-joint['C']*1))
for g in [lang=='en',lang=='zh']:
    for subset in [joint['C']&~m['C']['joint'],~m['C']['both']&joint['E'],~m['C']['both']&~joint['E'],joint['C']&~joint['E']]:
        for n in I[g&subset][:1]:
            example(n)
            for k in 'CDE':print('decoded gold positions',k,word(result[k][2*n]),word(result[k][2*n+1]))
