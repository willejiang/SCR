# Exploratory CPU timing. No prefilled cache reuse across trials.
from go import *
import numpy as np
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
items=json.load(open('data.json'))['test']
models={}
for k in (2,4):
    m=Future().eval()
    m.load_state_dict(torch.load(f'scr8501/artifacts/final8501k{k}.pt',map_location='cpu',weights_only=True))
    models[k]=m
@torch.inference_mode()
def run(row,k):
    start=time.perf_counter()
    h,_,c=q.start([row])
    pre=time.perf_counter()
    if k==1:
        for j in range(12):
            x=q.logits(h).argmax(1)
            if j<11:h,c=q.step(q.e[x][:,None],c)
        done=read=time.perf_counter()
    else:
        m=models[k]
        zs=[]
        for j in range(12//k):
            z=m.emit(h,k);zs.append(z)
            if j<12//k-1:h,c=q.advance(m.feedback(q,z),c,k)
        done=time.perf_counter()
        q.logits(torch.cat([m.translate(z,k) for z in zs],0)).argmax(-1)
        read=time.perf_counter()
    return np.array([pre-start,done-pre,read-done,read-start])*1000
for k in [1,2,4]:run(items[6],k)
stats={k:[] for k in [1,2,4]}
for i,row in enumerate(items[:4]+items[128:132]):
    for k in np.roll([1,2,4],i%3):
        stats[k].append(run(row,k))
np.savez('timing.npz',**{str(k):v for k,v in stats.items()})
for k,x in stats.items():print(k,'ms median prefill / loop / translate / total',np.median(x,axis=0).round(2),'range',np.min(x,axis=0)[3],np.max(x,axis=0)[3])
