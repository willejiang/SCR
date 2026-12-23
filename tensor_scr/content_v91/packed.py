# Post-hoc identifiability audit. Build every formatted pair solely from its lexical pieces.
exec(open('diagnose.py').read().split("print('arm unique")[0])
with torch.no_grad():
    for seed in (9101,9102):
        m=g.model('D1','cpu')
        m.load_state_dict(torch.load(root/f'D1{seed}.pt',map_location='cpu',weights_only=True)['model'])
        m.eval()
        q=m.content(ji[None])[0]
        tokenIDs=[tok.encode(' '+s).ids for s in strings]
        assert len(set(map(len,tokenIDs)))==1
        ts=torch.tensor(tokenIDs)
        ts=F.pad(F.normalize(e[ts],dim=-1)*g.math.sqrt(g.D),(0,0,0,12-ts.shape[1]))
        t=m.reduce(ts)*(ts.abs().sum(-1,keepdim=True)>0)
        pool=m.c[1](m.combine(t.reshape(-1,3,4,32).transpose(1,2).flatten(-2)).flatten(1))
        correct=torch.tensor([strings.index(t) for t in gold])
        assert (q-pool[correct]).abs().max()<1e-4
        order=F.normalize(m.order(q),dim=-1)@ext.T
        for label,sim in [('C-dictionary',F.normalize(q,dim=-1)@F.normalize(pool,dim=-1).T),('ordered',order)]:
            top=sim.topk(2).values
            got=np.array(strings)[sim.argmax(-1).numpy()]
            bypos=[sum(t[i]==s[i] for t,s in zip(gold,got)) for i in [1,2,4,5]]
            print(seed,label,'exact',sum(gold==got),'digit matches',bypos,'clear gaps',int(((top[:,0]-top[:,1])>1e-6).sum()))
            print(list(zip(gold[:4].tolist(),got[:4].tolist())))
