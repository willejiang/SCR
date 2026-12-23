from net import *
import json
def load(name):return [json.loads(s) for s in open(name+'.jsonl',encoding='utf-8-sig')]
flash=load('flash')
ans={v['id']:json.loads(v['result']) for v in flash}
assert len(ans)==25
for l in (8,32,128,512):
    t=batch(96,l,181000+l,test=True)
    for j in range(6):
        mode,k,p,d,actor=t.info[j,:5]
        tag=t.info[j,5+k]
        pred=ans[f'L{l}_{j}']
        print(l,j,'gold',k+1,d,t.info[j,5+p*l+k]+d,'returned',pred,'record tag',tag)
for a in 'ABCD+':
    rr=load('aux/rows' if a=='+' else 'rows')
    for seed in [8101,8102]:
        z=[r for r in rr if r['arm']==('B' if a=='+' else a) and r['l']!=256 and r['j']<6 and r['s']==seed]
        assert len(z)==24
        print(a,seed,'record/end/joint',sum(r['rec'] for r in z),sum(r['end'] for r in z),sum(r['end'] and r['rec'] and r['motion'] for r in z))
for l in (8,32,128,256,512):
    b=[r for r in rr if r['l']==l]
    print('aux',l,[sum(v['addr'] for v in b[j::3]) for j in range(3)],*[sum(v[k] for v in b) for k in ['addr','end','motion','oracle']],sum(v['end'] and v['addr'] for v in b),sum(r['swapJoint'] for r in b[::3]))
for r in load('aux/bob'):
    if r['l']==8:
        print('aux Bob',r['s'],[(r[k]['top']//4+1,r[k]['top']%4+1,round(r[k]['gold'],5),r[k]['end'][1][0]) for k in ['base','P','C','swap','query']])
