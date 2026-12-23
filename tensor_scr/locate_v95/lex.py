from score import *
from run import Qwen,Reader,load_d,content,tokens,torch,F,hashlib
torch.set_num_threads(3)
f=Path('../reason_v5/qwen/model.safetensors')
assert hashlib.sha256(f.read_bytes()).hexdigest()=='fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe'
q=Qwen(f,'cpu');q.e=q.e.half().float()
reader=Reader('C');reader.load_state_dict(torch.load('C9101.pt',map_location='cpu',weights_only=True)['reader'])
reader.eval().requires_grad_(False)
def ids(a,u):return [a['ids'][p] for p in a['spans'][u]]
gold=tokens([dict(ids=ids(a,u)) for a in rows for u in a['q'][:2]],'cpu')
c=content(load_d(9101,'cpu'),q,gold)
table=F.normalize(q.e[:,:128],dim=1).half().float()
def top(x):return torch.cat([(b@table.T).argmax(1) for b in F.normalize(x,dim=1).half().float().split(96)])
valid=gold>=0;length=valid.sum(1);good=reader.length(c).argmax(1)+1==length
pred=gold.clone();pred[valid]=top(reader(c)[valid])
ok=(pred==gold).all(1)
actual=torch.from_numpy(z['C']['lex'][I[:,None],np.stack([i,h],1)])
actual=(actual.view(-1,12)==gold).all(1)
g=m['C']['both']
for mask in [length>0,length==1,length>1]:
    print('words n',int(mask.sum()),'postpack,prepack,oracle_length,length_correct',*[int(a[mask].sum()) for a in (actual,good&ok,ok,good)])
for a in (actual,good&ok,ok):
    b=a.view(-1,2).all(1).numpy();print('both words',b.sum(),'joint',sum(g&b),'of',N)
print('lost in pack',int((ok&good&~actual).sum()),'gained',int((actual&~(good&ok)).sum()))
for n in I[:2]:
    example(n)
    for t in [2*n,2*n+1]:print('prepack gold length',tok.decode(pred[t,valid[t]].tolist()))
