from core import *
import time,json,sys
torch.set_grad_enabled(False);torch.set_num_threads(1)
root=Path('scr7501/artifacts')
def load(a,s):
    m=Model(a)
    ck=torch.load(root/f'{a}{s}.pt',map_location='cpu',weights_only=True)
    assert ck['step']==1800
    m.load_state_dict(ck['weights'])
    return m.eval()
def paired(y,kind):
    yy=y.clone()
    e=yy[1];b=yy[0];rc=e[...,1]==4
    if kind=='P':
        other=(b[...,2].sum(1)-e[...,2].sum(1))
        e[...,2][rc]=other
    if kind=='C':
        idx=(e[...,1]==3)
        e[...,0][idx]=torch.where(e[...,0][idx]==14,13,14)
    if kind=='block':e[...,0][e[...,1]==3]=15
    u=e[...,2].sum(1)
    a=(b[...,0]*(b[...,2]==u[:,None])).sum(1)
    d=e[...,0][e[...,1]==3]-13
    d=torch.where(d==2,0,d*2-1)
    yy[2,:,:,2][yy[2,:,:,1]==4]=u
    yy[2,:,:,0][yy[2,:,:,1]==6]=torch.where(d==0,20,18+(d==1).long())
    yy[3,:,:,2][yy[3,:,:,1]==4]=u
    yy[3,:,:,0][yy[3,:,:,1]==8]=a+d
    return yy
def first(m,x):
    return m(x[1],m.kv(x[0]))
def edit(z,donor,kind):
    new=z.clone()
    if kind=='zero':return new*0
    if kind=='nullP':new[...,48:]=0;return new
    r=4 if kind=='P' else 6
    def ix(t):return t[...,32+r].argmax(1)
    j=torch.arange(len(z));sl=slice(48,None) if kind=='P' else slice(0,32)
    new[j,ix(z),sl]=donor[j,ix(donor),sl]
    return new
def stats(m,y):
    x=code(y);z,st,mem,*_=first(m,x)
    if len(y)==3:return {'state':int(accuracy(m,y).sum())}
    p,t,_,_,at=m(z,mem)
    good=exact(read(z),y[2])&(st<0)
    ok=exact(read(p),y[3])&(t>0)
    stats=dict(first=int(good.sum()),final=int(ok.sum()),chain=int((good&ok).sum()),teacher=int(exact(read(m(x[2],mem)[0]),y[3]).sum()))
    for k in ['C','P','zero','nullP']:
        gold=paired(y,k) if k in ['C','P'] else y
        donor=first(m,code(gold))[0]
        zz=edit(z,donor,k)
        a,b,*_=m(zz,mem)
        field=lambda v:(v[...,0]*(v[...,1]==8)).sum(1)
        stats[k]=int((exact(read(a),gold[-1])&(b>0)).sum())
        stats[k+'_location']=int((field(read(a))==field(gold[-1])).sum())
        stats[k+'_changed']=int((field(read(a))!=field(read(p))).sum())
    return stats
if __name__=='__main__':
    for a in ['ref','plain','state']:
        for s in [7501,7502]:
            m=load(a,s)
            for split in sys.argv[1:]:
                print(a,s,split,stats(m,data(256,75501,split,arm=a)))
