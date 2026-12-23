from go import *
import numpy as np
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
root=Path(sys.argv[1])/'artifacts'
rows=json.load(open('data.json'))['test']
out={}
with torch.inference_mode():
 for seed in (8601,8602):
    for tag in ('query','margin','late'):
        name=tag+str(seed)
        m=Think().eval()
        m.load_state_dict(torch.load(root/(name+'.pt'),map_location='cpu',weights_only=True)['model'])
        y=torch.tensor(np.load(root/(name+'.npz'))['ref']).long()
        chunks=[]
        for i in range(0,192,16):
            _,_,c=q.start(rows[i:i+16])
            pieces=[]
            for j in range(3):
                a,_,_,c=m.emit(q,q.e[y[i:i+16,2*j:2*j+2]],c,Reader(),'C',tag!='late')
                pieces.append(q.logits(a).argmax(-1))
            chunks.append(torch.stack(pieces,1))
        out[name]=torch.cat(chunks).numpy()
        print(name,out[name].shape,flush=True)
np.savez('corrected.npz',**out)
