from go import *
torch.set_num_threads(6)
root=Path(sys.argv[1])/'artifacts'
class Clamp(Qwen):
    replace=None
    def logits(self,h):
        v=super().logits(h)
        if self.replace is not None and h.ndim==3 and h.shape[1]==3:
            # Force vocab expectation equal to this embedding for only the 1->2 message
            v[:,0].fill_(-torch.inf)
            v[:,0].scatter_(1,self.replace[:,None],0.)
        return v
q=Clamp('../reason_v5/qwen/model.safetensors','cpu')
rows=json.load(open('data.json'))['test']
rows=rows[:24]+rows[96:120]
with torch.inference_mode():
    t,y=teacher(q,rows,2)
    target=q.logits(t[:,1])
    x,c=q.prepare(rows)
    for arm in 'BCE':
        m=Think(arm)
        m.load_state_dict(torch.load(root/(arm+'8701.pt'),map_location='cpu',weights_only=True)['model'])
        for k,v in [('normal',None),('true',y[:,0]),('other',y[:,0].reshape(2,24).roll(1,1).flatten())]:
            q.replace=v
            u=m.emit(q,x,c)[0]
            s=q.logits(u[:,1])
            print(arm,k,'row2 match',int((s.argmax(-1)==y[:,1]).sum()),'of 48, KL',float(kl(s,target).mean()),flush=True)
