from go import *
from tokenizers import Tokenizer
torch.set_num_threads(6)
root=Path(sys.argv[1])/'artifacts'
class Audit(Qwen):
    capture=False
    def logits(self,h):
        v=super().logits(h)
        if self.capture and h.ndim==3 and h.shape[1]==3:
            self.trace.append(v[:,0].argmax(-1))
        return v
q=Audit('../reason_v5/qwen/model.safetensors','cpu')
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
rows=json.load(open('pairs.json'))
for i,r in enumerate(rows):
    suffix=' The answer' if i<24 else '答案'
    assert r['prefix'].endswith(suffix)
    r['ids']=tok.encode(r['prefix'][:-len(suffix)]).ids
    r['options']=[tok.encode((' The answer' if i<24 else '正确答案')+tok.decode(o)).ids for o in r['opts']]
    a,b=r['options']
    assert len(a)==len(b)==4 and a[:3]==b[:3] and a[-1]!=b[-1]
tests=json.load(open('data.json'))['test']
tests=tests[:24]+tests[96:120]
def model(n):
    m=Think(n[0],Port())
    m.load_state_dict(torch.load(root/(n+'.pt'),map_location='cpu',weights_only=True)['model'])
    return m.eval()
@torch.inference_mode()
def run():
    options=torch.tensor([r['options'] for r in rows])
    labels=torch.tensor([r['label'] for r in rows])
    gold=options[torch.arange(len(rows)),labels]
    x,c=q.prepare(rows)
    h,_,cache=q.start(rows)
    native=[]
    for i in range(3):
        native.append(q.logits(h).argmax(-1))
        h,cache=q.step(q.e[gold[:,i:i+1]],cache)
    scores={'native':q.logits(h).gather(1,options[:,:,-1])}
    raw={}
    for path in sorted(root.glob('[ABCDE]*.pt')):
        n=path.stem
        m=model(n)
        s=q.logits(m.emit(q,x,c)[0])
        if n[0] in 'BC':
            for edit in ('fact','para','offplan'):
                alt=q.logits(m.emit(q,x,c,edit)[0])
                scores[n+edit]=alt[:,3].gather(1,options[:,:,1+2])
                raw[n+edit]=alt.argmax(-1)
        scores[n]=s[:,3].gather(1,options[:,:,-1])
        raw[n]=s.argmax(-1)
    hit=scores['native'].argmax(1)==labels
    print('name, correct, retained, paraphrase, facts, full format',flush=True)
    for n,s in scores.items():
        a=s.argmax(1)==labels
        grid=a.reshape(12,2,2)
        print(n,int(a.sum()),int((hit&a).sum()),int(grid.all(1).sum()),int(grid.all(2).sum()),int((raw[n]==gold).all(1).sum()) if n in raw else '-',flush=True)
    np.savez('fourth.npz',**{k:v.numpy() for k,v in scores.items()},**{'raw'+k:v.numpy() for k,v in raw.items()})

    for n in ('B8901','B8902','C8901','C8902'):
        a=scores[n].argmax(-1)
        print(n,'fact,para,off flips',*[int((a!=scores[n+k].argmax(-1)).sum()) for k in ('fact','para','offplan')])
run()
