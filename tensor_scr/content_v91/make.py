from build import old,save
s=old('net.py').replace('self.k=k','self.k="F";self.arm=k').replace('c=self.c(w)','c=self.content(w)').replace('def pair(self', '''# Shared ordered lexical decoder plus exact legacy mean-head diagnostic
        self.order=nn.Linear(128,12*128)
        if k[0]=='B':
            self.score=nn.Linear(896,4)
            self.bias=nn.Parameter(torch.randn(12,4)*.4)
            self.reduce=nn.Linear(896,32)
        if k[0]=='C':
            self.reduce=nn.Linear(896,128)
            self.position=nn.Parameter(torch.randn(12,128)*.35)
            self.layer=nn.TransformerEncoderLayer(128,4,256,0.,batch_first=True,norm_first=True)
        if k[0]=='D':
            self.reduce=nn.Linear(896,32)
            self.combine=nn.Linear(96,32)
    def content(self,w):
        if self.arm[0]=='A':return self.c(self.mean[w])
        ids=self.ids[w]
        mask=ids!=0
        x=self.emb[ids]
        k=self.arm[0]
        if k=='B':
            att=(self.score(x)+self.bias).masked_fill(~mask.unsqueeze(-1),-1e4).softmax(-2)
            a=(att.transpose(-1,-2)@self.reduce(x)).flatten(-2)
        if k=='C':
            t=(self.reduce(x)+self.position).reshape(-1,12,128)
            a=self.layer(t,src_key_padding_mask=~mask.view(-1,12))[:,0].reshape(*w.shape,128)
        if k=='D':
            t=self.reduce(x)*mask.unsqueeze(-1)
            a=self.combine(t.reshape(*w.shape,3,4,32).transpose(-2,-3).flatten(-2)).flatten(-2)
        return self.c[1](a)
    def pair(self''')
s=s.replace('lex=(1-F.cosine_similarity(self.lex(c),w,dim=-1))[valid].mean()', '''ix=w[valid]; cc=c[valid]
        old=(1-F.cosine_similarity(self.lex(cc),self.mean[ix],dim=-1)).mean()
        pred=F.normalize(self.order(cc),dim=-1)
        lex=(1-(pred*self.targets[ix]).sum(-1)).mean()
        aux=0
        if self.arm[1]=='1':
            unique,labels=ix.unique(return_inverse=True)
            aux=.3*F.cross_entropy((pred@self.targets[unique].T)/.06,labels)''').replace('loss=lex+', 'loss=lex+old+aux+')
save('net.py',s)
s=old('go.py')
s=s.replace('def cache(q,rows):','''def prepare(q,tr,te):
    global vocab,bank
    vocab={}
    for a in tr+te:
        a['index']=[]
        for word,span in zip(a['w'],a['spans']):
            key=tuple(a['ids'][j] for j in span)
            if key not in vocab:vocab[key]=word
    lut={k:i for i,k in enumerate(vocab)}
    for a in tr+te:
        a['index']=[lut[tuple(a['ids'][j] for j in span)] for span in a['spans']]
    uniq=sorted({j for k in vocab for j in k});num={t:i+1 for i,t in enumerate(uniq)}
    dev=q.e.device
    ids=torch.tensor([[num[t] for t in k]+[0]*(12-len(k)) for k in vocab],device=dev)
    raw=F.pad(q.e[uniq].float(),(0,0,1,0))
    mean=F.normalize(raw[ids].sum(1),dim=1)*math.sqrt(D)
    emb=F.normalize(raw,dim=1)*math.sqrt(D)
    targets=F.normalize(F.normalize(emb[:,:128],dim=1)[ids].flatten(1),dim=1)
    bank=dict(ids=ids,mean=mean,emb=emb,targets=targets)
def model(k,dev):
    m=Codec(k).to(dev)
    for a,b in bank.items():setattr(m,a,b)
    return m
def cache(q,rows):''').replace('F.normalize(w[:,:L],dim=2)*math.sqrt(D)',"tag('index')").replace('m=Codec(k).cuda()',"m=model(k,'cuda')").replace('m.c[0],','m.order,').replace("k=='F'","True")
s=s.replace("d['lex']=(F.normalize(m.lex(c),dim=2)@bank.T).argmax(-1)",'''d['lex']=(F.normalize(m.order(c),dim=2)@m.targets.T).argmax(-1)
    d['old']=(F.normalize(m.lex(c),dim=2)@m.mean.T).argmax(-1)
    d['idx']=w''')
s=s.replace('    smoke=cache','    prepare(q,tr,te)\n    smoke=cache').replace("in 'ABCDEF'","in [a+b for a in 'ABCD' for b in '01']").replace('(9001,9002)','(9101,9102)')
s=s[:s.index('    vocab={}',s.index('    data=cache'))]+'''    json.dump(list(vocab.values()),open(out/'words.json','w'),ensure_ascii=False)
    print('cache',len(vocab),time.time()-tic)
'''+s[s.index('    del q'):]
s=s.replace('%140','%160')
save('go.py',s)
