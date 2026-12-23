import json,numpy as np
from net import batch
def load(name):return [json.loads(k) for k in open(name+'.jsonl',encoding='utf-8-sig')]
rows=load('rows')
assert len(rows)==3840
flash=load('flash')
assert len(flash)==25
ans={r['id']:json.loads(r['result']) for r in flash}
print('Flash tokens',sum(x['usage']['total_tokens'] for x in flash))
for l in (8,32,128,512):
    t=batch(96,l,181000+l,test=True)
    vals=[]
    for j in range(6):
        mode,k,p,d,actor=t.info[j,:5]
        gold=[k+1,d,t.info[j,5+l*p+k]+d]
        hit=np.array(ans[f'L{l}_{j}'])==gold
        vals.append([*hit,hit.all()])
    print('Flash',l,np.sum(vals,axis=0))
print('Bob',ans['Bob'])
for arm in 'ABCD':
    rr=[r for r in rows if r['arm']==arm]
    print(arm,'matched record, motion, end, joint /12')
    for l in (8,32,128,512):
        a=[r for r in rr if r['l']==l and r['j']<6]
        print(l,np.sum([[r['rec'],r['motion'],r['end'],r['rec'] and r['motion'] and r['end']] for r in a],axis=0))
    print('L addr end joint motion entity oracle forced stable /192, addr by type /64, addr by seed /96, mean gold mass by type')
    for l in (8,32,128,256,512):
        a=[r for r in rr if r['l']==l]
        for r in a:r['joint']=r['addr'] and r['motion'] and r['end']
        print(l,*[sum(r[k] for r in a) for k in 'addr end joint motion entity oracle forced rowStable'.split()],
              [sum(r['addr'] for r in a if r['j']%3==j) for j in range(3)],
              [sum(r['addr'] for r in a if r['s']==s) for s in (8101,8102)],
              [round(float(np.mean([r['mass'] for r in a if r['j']%3==j])),3) for j in range(3)])
    print('L, tag only: end,swap,query,/64; all: wrong addr+right end,right addr+wrong end,forced success/different')
    for l in (8,32,128,256,512):
        a=[r for r in rr if r['l']==l]
        print(l,*[sum(r[k] for r in a if r['j']%3==0) for k in ('end','swapJoint','queryJoint')],
              sum(r['end'] and not r['addr'] for r in a),sum(not r['end'] and r['addr'] for r in a),
              sum(r['forced'] and r['different'] for r in a),sum(r['different'] for r in a))
for r in load('bob'):
    print(r['arm'],r['s'],r['l'],[(r[k]['top']//4+1,r[k]['top']%4+1,round(r[k]['peak'],3),r[k]['end'][1][0]) for k in ['base','P','C','swap','query']],r['lastForcedEndpoint'],r['oracleEndpoint'])
    if r['arm']=='B' and r['l']==8:print(np.round(r['base']['heads'],4),r['base']['move'],r['base']['end'],r['gold'],r['alt'])
