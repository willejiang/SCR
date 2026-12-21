"""New paired streams. Two-digit codes, independent splits."""
import numpy as np
import torch
WIDTHS=(5,5,5,5,6,6,2,2,2,5)

def code_pairs(split):
    familiar=[i for i in range(25) if (i%5-i//5)%5!=2]
    novel=[i for i in range(25) if i not in familiar]
    pairs=np.array([(a,b) for a in familiar for b in familiar if a<b])
    ix=np.random.default_rng(70000).permutation(len(pairs))
    if split=='novel':
        return np.array([(a,b) for a in novel for b in familiar+novel if a!=b and (b in familiar or a<b)])
    return pairs[{'train':ix[:120],'dev':ix[120:150],'test':ix[150:]}[split]]

def truth(tag,w,p):
    r,b=w.T
    a,u=tag.T
    act=np.where(r+b<=3,4,2*p+(np.where(p,b,r)>3))
    return np.column_stack([a//5,a%5,u//5,u%5,r-1,b-1,r<=3,b<=3,p,act]).astype(np.int64)

def make(split,n,depth,seed,style='mixed'):
    rng=np.random.default_rng(seed)
    idx=np.arange(n)
    pairs=code_pairs(split)
    tags=pairs[rng.integers(len(pairs),size=n)].copy()
    rev=rng.random(n)<.5
    tags[rev]=tags[rev,::-1]
    wt=rng.integers(1,7,(n,2))
    pr=rng.integers(2,size=n)
    first=rng.integers(2,size=n)
    order=np.column_stack([first,1-first])
    x=np.stack([order,tags[idx[:,None],order],wt[idx[:,None],order]-1,(order==pr[:,None]).astype(int)],2)
    truth_seq=[truth(tags,wt,pr)]
    seq=[]
    for i in range(depth):
        k=rng.integers(2,size=n)
        key=tags[idx,k]
        amount=rng.integers(1,7,n)
        # Uniform distractors from visible inventory excluding the two live codes.
        score=rng.random((n,25))
        score[:,[2,8,14,15,21]]=-1
        score[idx[:,None],tags]=-1
        other=score.argmax(1)
        if style=='training':
            kind=rng.choice(4,n,p=[.075,.075,.3,.55])
        else:
            if style=='quiet': kind=np.zeros(n,int)
            elif style=='noise': kind=np.full(n,2)
            elif style=='mixed':
                kind=np.full(n,3 if i%4==0 else 2)
                if i%4==0:
                    amount=rng.integers(1,4,n)+3*(wt[idx,k]<=3)
            elif style=='dense': kind=np.full(n,3)
            elif style=='repeat':
                kind=np.full(n,3)
                amount=wt[idx,k].copy()
            elif style=='reversal':
                kind=np.full(n,3)
                if i%2==0:
                    prev=wt[idx,k].copy()
                    pair_k=k.copy()
                    amount=rng.integers(1,4,n)+3*(prev<=3)
                else:
                    k=pair_k
                    key=tags[idx,k]
                    amount=prev
            else: raise ValueError(style)
        match=kind==3
        wt[idx[match],k[match]]=amount[match]
        seq.append(np.column_stack([np.minimum(kind,2),np.where(match,key,other),amount-1]))
        truth_seq.append(truth(tags,wt,pr))
    return x,np.stack(seq),np.stack(truth_seq)
def pack(t,dev):
    return tuple(torch.as_tensor(x,device=dev) for x in t)
