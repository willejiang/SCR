"""Frozen-reader floor: direct D1 to v92 C. No v93 reconstruction; no grammar labels."""
from reader import *
from safetensors import safe_open
torch.set_num_threads(5)
with safe_open('../reason_v5/qwen/model.safetensors',framework='pt',device='cpu') as f:
    q=type('Q',(),{'e':f.get_tensor('model.embed_tokens.weight').half()})()
table=F.normalize(q.e[:,:128].float(),dim=1).half().float().contiguous()
items=[a for a in json.load(open('data.json'))['test'] if a['complex']]
keys=[tuple(a['ids'][s] for s in sp) for a in items for sp in a['spans']]
seq=list(dict.fromkeys(keys))
y=tokens([dict(ids=list(t)) for t in seq],'cpu')
print('types',len(seq),'tokens',len(keys),flush=True)
with torch.no_grad():
    for seed in [9101,9102]:
        m=load_d(seed,'cpu');reader=Reader('C')
        reader.load_state_dict(torch.load(f'C{seed}.pt',map_location='cpu',weights_only=True)['reader'])
        reader.eval()
        pairs=[]
        for batch in y.split(256):
            c=content(m,q,batch)
            flags=torch.arange(12)[None,:]<=reader.length(c).argmax(1)[:,None]
            x=F.normalize(reader(c)[flags],dim=1).half().float()
            pred=torch.full_like(batch,-1)
            pred[flags]=torch.cat([(a@table.T).argmax(1) for a in x.split(128)])
            pairs.extend((pred==batch).all(1).tolist())
        good=dict(zip(seq,pairs))
        for lang in ['en','zh']:
            got=[good[tuple(a['ids'][s] for s in sp)] for a in items if a['lang']==lang for sp in a['spans']]
            print(seed,lang,sum(got),len(got),flush=True)

