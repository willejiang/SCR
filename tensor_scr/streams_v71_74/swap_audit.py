from evaluate import *
# Additional tests after seeing lock results. No gate changes to the reported rollout.
results=[]
for split in ['test','novel']:
    x,o,g=pack(batch('split',256,512,741031,split,'dense'),'cpu')
    for s in seeds:
        m=load('split',s)
        z=m.start(x)[0]
        p=[]
        for step in range(4):
            z,_=m.step(z,o[0],[])
            pred=predict(m.readout(z))
            gold=g[1 if step%2==0 else 0]
            p.append([int((pred[:,:4]==gold[:,:4]).all(1).sum()),int((pred[:,4:]==gold[:,4:]).all(1).sum())])
        # Keep input and weights, interchange the previous P entries only on an explicit swap command
        z=m.start(x)[0];alive=torch.ones(len(x),dtype=torch.bool)
        for t,pkt in enumerate(o):
            if t%128==0:z=torch.cat([z[:,:,:48],z.flip(1)[:,:,48:]],-1)
            else:z=m.step(z,pkt,[])[0]
            good=(predict(m.readout(z))==g[t+1]).all(1)
            alive&=good
        results.append(dict(split=split,seed=s,four_consecutive_id_other=p,exact_permutation_path=int(alive.sum()),exact_permutation_end=int(good.sum())))
Path('swap_audit.json').write_text(json.dumps(results))
print(results)
