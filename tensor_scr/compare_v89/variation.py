from go import *
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
root=Path(sys.argv[1])/'artifacts'
rows=json.load(open('data.json'))['test']
with torch.inference_mode():
    cache=[q.prepare(rows[i:i+12]) for i in (0,12,96,108)]
    for n in ['B8901','B8902','C8901','C8902']:
        m=Think(n[0],Port())
        m.load_state_dict(torch.load(root/(n+'.pt'),map_location='cpu',weights_only=True)['model'])
        captures=[]
        def grab(mod,inputs,out):
            u=out.tanh()
            captures.append([(u-u.roll(1,0)).norm()/u.norm(),(u-u.flip(1)).norm()/u.norm()])
        m.use.register_forward_hook(grab)
        for x,c in cache:m.emit(q,x,c)
        print(n,'L12 L18; donor and flip relative change',torch.tensor(captures).view(-1,2,2).mean(0).tolist(),flush=True)
