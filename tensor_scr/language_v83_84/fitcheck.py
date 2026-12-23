from net import *
from collections import Counter
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
models={}
for seed in [8401,8402]:
    for pre in [False,True]:
        m=Adapter()
        state=torch.load(f'scr8401/artifacts/'+(f'anchors{seed}.pt' if pre else f's{seed}.pt'),map_location='cpu',weights_only=True)
        m.load_state_dict(state if pre else state['model'])
        models[(seed,pre)]=m.eval()
@torch.no_grad()
def check(rows):
    hits=Counter();simple=0
    for i in range(0,len(rows),16):
        b=rows[i:i+16];h,f,_=q.start(b)
        labels=torch.tensor([r['gold'] for r in b])
        for k,m in models.items():
            p=m(h,f)[1]
            hits[k]+=int(exact(p,labels).sum())
        simple+=sum(set(r['gold'])=={0,len(r['words'])-1,len(r['words'])} for r in b)
    print(len(rows),hits,'last2',simple,flush=True)
d=json.load(open('data.json'))
check(d['test']);check(d['train'])
