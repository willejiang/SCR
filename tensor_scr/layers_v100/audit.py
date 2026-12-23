# Run only after archive verification. Recount independently by iteration.
import sys,json,numpy as np,torch
from pathlib import Path
root=Path(sys.argv[1])/'artifacts'
rows=json.load(open('data.json'))['test']
for seed in [9101,9102]:
    arms={k:dict(np.load(root/(k+str(seed)+'.npz'))) for k in 'ABCDES'}
    def decisions(k,n,i,r,p):
        g=arms[k[0]][k[1:] or 'normal'][n,i]
        return bool(g[0]==r),bool(g[1]==p)
    def words(k,n,i):
        a=rows[n];y=arms[k]['lex'][n,i];return y[y>=0].tolist()==[a['ids'][t] for t in a['spans'][i]]
    targets=[(n,i,r,a['h'][i]) for n,a in enumerate(rows) for i,r in enumerate(a['r']) if r in (2,3,4)]
    flags={}
    for k in ['A','B','C','D','E','S','Sswap','Smean','Euniform']:
        hits=np.array([decisions(k,*t) for t in targets])
        flags[k]=np.column_stack([hits,hits.all(1)])
        if len(k)>1:continue
        correct=hits.all(1)
        lex=np.array([words(k,n,i) and words(k,n,p) for n,i,r,p in targets])
        print(seed,k,len(targets),'R P RP lexical RPlex',*hits.sum(0),sum(correct),sum(lex),sum(correct&lex),'role only wrong,head only wrong,both wrong',sum(~hits[:,0]&hits[:,1]),sum(hits[:,0]&~hits[:,1]),sum(~hits.any(1)))
    for a,b in [('E','A'),('S','E'),('S','Sswap'),('S','Smean'),('E','Euniform')]:
        print(seed,a,b,'gains R P RP',*(flags[a]&~flags[b]).sum(0),'losses',*(~flags[a]&flags[b]).sum(0))
    weights=torch.load(root/('S'+str(seed)+'.pt'),weights_only=True,map_location='cpu')['model']['alpha'].softmax(1)
    print('TV distance',float((weights[0]-weights[1]).abs().sum()/2))
    with open('weights'+str(seed)+'.csv','w') as f:
        shared=torch.load(root/('E'+str(seed)+'.pt'),weights_only=True,map_location='cpu')['model']['alpha'].softmax(1)
        print('depth,shared,role,pointer',file=f)
        for l in range(24):print(l+1,float(shared[0,l]),*weights[:,l].tolist(),sep=',',file=f)
