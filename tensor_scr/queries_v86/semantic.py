from go import *
import numpy as np
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
root=Path(sys.argv[1])/'artifacts'
def trained(m,name):
    m.load_state_dict(torch.load(root/(name+'.pt'),map_location='cpu',weights_only=True)['model'])
    return m.eval()
def emit(name,s,reader,rows):
    m=trained(Think(),name+str(s))
    x,c=q.prepare(rows)
    h,r,p,cache=m.emit(q,x,c,reader,'C',name!='late')
    return q.logits(h[:,1])
@torch.no_grad()
def check(rows,opts):
    n=len(rows);i=torch.arange(n)
    assert (opts[:,0,0]==opts[:,1,0]).all() and (opts[:,0,1]!=opts[:,1,1]).all()
    h,_,cache=q.start(rows)
    native=q.logits(q.step(q.e[opts[:,0,:1]],cache)[0])
    def scores(x):return x.gather(1,opts[:,:,1])
    result={'native':scores(native),'repeatH':scores(q.logits(h))}
    for s in [8601,8602]:
        reader=trained(Reader(),'reader'+str(s))
        for k in ['late','query','margin']:
            result[k+str(s)]=scores(emit(k,s,reader,rows))
    return {k:v.numpy() for k,v in result.items()}
def report(title,values,labels):
    print(title,len(labels),flush=True)
    preds={n:v.argmax(1) for n,v in values.items()}
    successes=preds['native']==labels
    for name,y in preds.items():
        correct=y==labels
        print(name,'correct',correct.sum(),'retained',sum(correct&successes),'/',sum(successes),end=' ')
        if title=='templates':
            grid=correct.reshape(-1,2,2)
            print('paraphrase both correct',grid.all(1).sum(),'facts both correct',grid.all(2).sum(),'all4',grid.all((1,2)).sum(),'unchanged', (y.reshape(-1,2,2)[:,0]==y.reshape(-1,2,2)[:,1]).sum(),end=' ')
        else:print('pair',correct.reshape(-1,2).all(1).sum(),end=' ')
        print(flush=True)
rows=json.load(open('pairs.json'))
opts=torch.tensor([r['opts'] for r in rows])
answers=np.array([r['label'] for r in rows])
def run(rows,opts):
    results=[check(rows[j:j+8],opts[j:j+8]) for j in range(0,len(rows),8)]
    return {k:np.concatenate([v[k] for v in results]) for k in results[0]}
v=run(rows,opts);np.savez('semantic.npz',**v);report('templates',v,answers)
data=json.load(open('data.json'))['test']
ref=np.load(root/'query8601.npz')['ref']
groups={};pairs=[]
for i,row in enumerate(data):
    pool=groups.setdefault((row['lang'],int(ref[i,0])),[])
    j=next((j for j in pool if ref[i,1]!=ref[j,1]),None)
    if j is None:pool.append(i)
    else:pairs.extend([j,i]);pool.remove(j)
opts=torch.tensor(ref[pairs,:2]).view(-1,2,2).repeat_interleave(2,0)
v=run([data[j] for j in pairs],opts)
np.savez('natural.npz',indices=pairs,**v)
report('matched',v,np.arange(len(pairs))%2)
