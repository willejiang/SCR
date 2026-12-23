"""Additional frozen diagnostic, not part of primary scoring. Omit the final period, keeping all earlier word features unchanged by causality."""
from go import *
torch.set_num_threads(4)
rows=json.load(open('data.json'))['test']
sel=[]
for lang in ['en','zh']:
    sel.extend([i for i,a in enumerate(rows) if a['complex'] and a['lang']==lang and a['w'][-1] in ('.','。')][:64])
items=[rows[i] for i in sel]
cache=Path('cpu_features.pt')
@torch.no_grad()
def build():
    path=Path('../reason_v5/qwen/model.safetensors')
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
    q=Qwen(path,'cpu')
    batches=[prepare(q,items[i:i+5])[:2] for i in range(0,len(items),5)]
    h,v=[torch.cat(z) for z in zip(*batches)]
    # test cached features vs physically omitted punctuation on sample
    subset=[dict(a,ids=a['ids'][:a['spans'][-1][0]],spans=a['spans'][:-1]) for a in items[:4]]
    h2,v2=prepare(q,subset)[:2]
    print('CPU prefix check',float((h2[v2]-h[:4][v2]).abs().max()))
    assert torch.allclose(h2[v2],h[:4][v2],atol=.003,rtol=.002)
    words=[dict(ids=[a['ids'][i] for i in s]) for a in items for s in a['spans']]
    y=tokens(words,'cpu')
    payload=dict(h=h,v=v,sel=sel)
    for seed in [9101,9102]:
        c=torch.zeros(len(items),M,128)
        m=load_d(seed,'cpu')
        c[v]=torch.cat([content(m,q,b) for b in y.split(256)])
        payload[seed]=c
    torch.save(payload,cache)
@torch.no_grad()
def run():
    root=Path(sys.argv[1])/'artifacts'
    payload=torch.load(cache,map_location='cpu',weights_only=True);assert payload['sel']==sel
    h,v=payload['h'],payload['v']
    print('name lang N merge_jaccard identical_sentences CPU_GPU_gate_agree CPU_GPU_positive_edges')
    for path in sorted(root.glob('*.pt')):
        name=path.stem;seed=int(name[-4:]);data=payload[seed]
        ck=torch.load(path,map_location='cpu',weights_only=True);assert ck['i']==1200
        m=Grain(name[:2]);m.load_state_dict(ck['model']);m.eval()
        u=m.encode(h,data,v)[0]
        a,b,_=m.decode(*u)
        pred=torch.stack([a.argmax(-1),b.argmax(-1)],-1)
        ref=np.load(root/(name+'.npz'))
        normal=u[3].bool()
        v2=v.clone();v2[torch.arange(len(items)),v.sum(1)-1]=False
        altered=m.encode(h,data,v2)[0][3].bool()
        for lang in ['en','zh']:
            ix=torch.tensor([a['lang']==lang for a in items])
            valid=v2&torch.roll(v2,-1,1)&ix[:,None]
            left=normal&valid;right=altered&valid
            pct=lambda a,b:round(float(a)/max(1,float(b)),5)
            gpu=torch.tensor(ref['merge'][sel])
            orig=torch.tensor(ref['out'][sel])
            nonempty=ix[:,None]&v&(orig[:,:,0]>0)
            print(name,lang,int(ix.sum()),pct((left&right).sum(),(left|right).sum()),int((left[ix]==right[ix]).all(1).sum()),pct((normal[valid]==gpu[valid]).sum(),valid.sum()),pct((pred[nonempty]==orig[nonempty]).all(1).sum(),nonempty.sum()))
if len(sys.argv)==1:build()
else:run()
