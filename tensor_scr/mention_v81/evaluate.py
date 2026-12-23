from net import *
import sys,json
from pathlib import Path
torch.set_num_threads(4)
root=Path(sys.argv[1])/'artifacts'
def address(o):return o[2].mean(1).argmax(1)
def edit(t,addr):
    x=t.x.flatten(1,2)
    cells=x[torch.arange(len(x)),addr,:32].argmax(1)
    y=t.end.clone();y[:,1,:32]=F.one_hot(cells+torch.tensor(t.info[:,3]),32).float()
    return y
def force(i,n):return F.one_hot(i,n).float()
@torch.no_grad()
def score(m,t,example=False):
    x,e,q=t[:3];n,l=x.shape[:2];i=torch.arange(n)
    h=m.encode(x)[0]
    def call(query=q,z=None,w=None):return m(x,e,query,z,w,h)
    z,y,a,r=o=call()
    pred=address(o);gold=t.addr;avg=a.mean(1)
    v=x.flatten(1,2)
    nxt=((gold//4+1)%l)
    p=torch.tensor(t.info[:,2]);alt=4*nxt+x[i,nxt,:,49:51].gather(2,(p-1)[:,None,None].expand(-1,4,1)).squeeze(2).argmax(1)
    same=exact(t.end,edit(t,alt))
    correct=call(w=force(gold,l*4))[1]
    wrong=call(w=force(alt,l*4))[1]
    query=q.clone();query[:,:32]=tags_t=torch.tensor(tags[t.info[np.arange(n),5+nxt.numpy()]])
    query[:,42:45]=torch.tensor([1.,0,0])
    q2=call(query)
    rowflip=m(x.flip(2),e,q)
    xx=x.clone()
    ma=xx[i,gold//4,:,41].argmax(1);mb=xx[i,nxt,:,41].argmax(1)
    xx[i,gold//4,ma],xx[i,nxt,mb]=x[i,nxt,mb],x[i,gold//4,ma]
    swap=m(xx,e,q)
    d=dict(motion=exact(z,t.motion),end=exact(y,t.end),addr=pred==gold,rec=pred//4==gold//4,
           entity=v[i,pred,48:].argmax(-1)==p,mass=avg[i,gold],peak=avg.max(1).values,
           oracle=exact(correct,t.end),forced=exact(wrong,edit(t,alt)),different=~same,
           rowStable=exact(rowflip[1],y),queryJoint=(address(q2)==alt)&exact(q2[1],edit(t,alt)),
           swapJoint=(address(swap)==alt)&exact(swap[1],edit(t,alt)),top=pred,ref=gold,
           endpoint=ids(y)[:,1,0],target=ids(t.end)[:,1,0],direction=ids(z)[:,2,0])
    if not example:return [{k:v[j].item() for k,v in d.items()} for j in range(n)]
    def show(o):
        z,y,a,r=o
        return dict(move=ids(z)[0].tolist(),end=ids(y)[0].tolist(),heads=a[0].reshape(-1,l,4).sum(-1).tolist(),top=int(address(o)),peak=float(a.mean(1).max()),gold=float(a.mean(1)[0,gold[0]]))
    donor=e.clone();donor[...,49:51]=donor[...,49:51].flip(-1)
    zp=z.clone();zp[:,1,48:]=m(x,donor,q,encoded=h)[0][:,1,48:]
    donor=e.clone();donor[...,13:15]=donor[...,13:15].flip(-1)
    zc=z.clone();zc[:,2,:32]=m(x,donor,q,encoded=h)[0][:,2,:32]
    last=4*(l-1)+int(x[0,-1,:,49].argmax())
    return dict(base=show(o),P=show(call(z=zp)),C=show(call(z=zc)),swap=show(swap),query=show(q2),
                lastForcedEndpoint=int(ids(call(w=force(torch.tensor([last]),4*l))[1])[0,1,0]),oracleEndpoint=int(ids(correct)[0,1,0]),
                info=t.info[0].tolist(),gold=int(gold),last=last,alt=int(alt),layout=x[0,:,:,48:].argmax(-1).tolist())
with open('rows.jsonl','w') as f,open('bob.jsonl','w') as b:
    for arm in 'BACD':
        for s in [8101,8102]:
            m=Net(arm).eval()
            m.load_state_dict(torch.load(root/f'{arm}{s}.pt',map_location='cpu',weights_only=True)['weights'])
            for l in [1,8]:
                print(json.dumps(dict(arm=arm,s=s,l=l,**score(m,batch(1,l,75501,test=True,bob=True),True))),file=b,flush=True)
            for l in [8,32,128,256,512]:
                t=batch(96,l,181000+l,test=True)
                data=[]
                for j in range(0,96,8):
                    data+=score(m,Batch(*(a[j:j+8] for a in t)))
                for j,row in enumerate(data):
                    print(json.dumps(dict(arm=arm,s=s,l=l,j=j,**row)),file=f)
                f.flush()
                print(arm,s,l,sum(r['addr'] for r in data),sum(r['end'] for r in data),flush=True)
