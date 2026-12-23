from reverse import *
def decode(x,old,table):
    y=old.clone()
    lens=reader.length(x).argmax(1)+1
    sel=lens==1
    y[sel]=-1;y[sel,0]=top(x[sel],single(table))
    # For up to four pieces D1 has no stride-4 collisions.
    # Remove unknown global scale, mean and affine combine bias by projection.
    layer=codec.c[1]
    blocks=((x-layer.bias)/layer.weight).reshape(-1,4,32)
    basis=torch.linalg.qr(torch.stack([torch.ones(32),codec.combine.bias],1)).Q
    def proj(a):return a-(a@basis)@basis.T
    sel=(lens>1)&(lens<=4)
    mask=sel[:,None]&(torch.arange(4)[None,:]<lens[:,None])
    y[sel]=-1
    y[:,:4][mask]=top(proj(blocks[mask]),proj(table@codec.combine.weight[:,:32].T))
    return y
if __name__=='__main__':
    tab=vocab()
    for k in 'CDE':
        x,y,old=get(k);new=decode(x,old,tab)
        check(k,x,y,old,new)
        for n in range(1,6):
            g=((y>=0).sum(1).clamp_max(5)==n)
            print('len',n,int(g.sum()),int((old[g]==y[g]).all(1).sum()),int((new[g]==y[g]).all(1).sum()))
        if k=='C':
            for t in torch.where(((y>=0).sum(1)>1)&(old!=y).any(1))[0][:5]:
                print('multi',int(t)//2,*[tok.decode(b[t][b[t]>=0].tolist()) for b in (old,new,y)])
