"""Post-hoc frozen diagnostics. No updates. Gold previous pieces only for D's isolated evaluation."""
from go import *
from safetensors import safe_open
from collections import Counter
torch.set_num_threads(4)
root=Path(sys.argv[1])/'artifacts'
raw=json.load(open('data.json'));te=raw['test']
with safe_open('../reason_v5/qwen/model.safetensors',framework='pt',device='cpu') as f:
    e=f.get_tensor('model.embed_tokens.weight').half().float()
q=type('Q',(),{'e':e})()
small=F.normalize(q.e[:,:128],dim=1).contiguous()
y=tokens(te,'cpu');mask=y>=0
def full_top(x):
    # fp16 quantized operands, float32 dot; compare free prefix reproduction
    a=F.normalize(x,dim=-1).half().float()
    return torch.cat([(chunk@rounded.T).argmax(1) for chunk in a.split(128)])
rounded=small.half().float()
with torch.no_grad():
    for seed in [9101,9102]:
        b=load_d(seed,'cpu');c=content(b,q,y)
        for k in 'ABCDE':
            ck=torch.load(root/f'{k}{seed}.pt',map_location='cpu',weights_only=True)
            assert ck['i']==1600
            m=Reader(k);m.load_state_dict(ck['reader']);m.eval()
            ans=torch.from_numpy(np.load(root/f'{k}{seed}.npz')['pred'][:len(te)])
            length=(ans>=0).sum(1)
            diff=(length!=m.length(c).argmax(1)+1).sum().item()
            print(k+str(seed),'CPU length mismatch',diff)
            if k!='D':continue
            keep=mask&(ans>=0)
            a=m(c,shift(y,small));f=m(c,shift(ans,small))
            # Find only positions where the prefixes actually differed
            affected=(F.pad((ans!=y).long()[:,:-1],(1,0)).cumsum(1)>0)&keep
            for tag in ['en','zh','pair','new']:
                sel=torch.tensor([v['kind']==tag for v in te]);ix=affected&sel[:,None]
                if not ix.any():continue
                tf=full_top(a[ix]);fr=full_top(f[ix])
                print(seed,tag,'positions after divergent prefix in common length',len(tf),'orig correct',int((ans[ix]==y[ix]).sum()),'CPU free',int((fr==y[ix]).sum()),'CPU true prefix',int((tf==y[ix]).sum()),'CPU GPU free agreement',int((fr==ans[ix]).sum()))
        for tag in ['en','zh','pair','new']:
            sel=torch.tensor([v['kind']==tag for v in te])
            vectors=F.normalize(c[sel],dim=1)
            print(seed,tag,'C distinct in test group',int(((vectors@vectors.T).topk(2).values[:,1]<1-1e-6).sum()),len(vectors))

