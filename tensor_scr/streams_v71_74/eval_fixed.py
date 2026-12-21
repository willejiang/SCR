from evaluate import *
sys.path.insert(0,'fixed')
from window import Window,window_predict
torch.set_num_threads(3)
res=[]
for s in seeds:
    m=Window().eval()
    ck=torch.load(f'fixed/scr7404/artifacts/window{s}.pt',map_location='cpu',weights_only=True)
    assert ck['step']==1800
    m.load_state_dict(ck['weights'])
    for split in ['test','novel']:
        for style in ['repeat','dense']:
            x,o,g=pack(make(split,256,512,741031,style),'cpu')
            pred=[window_predict(m(x,o[:9])).transpose(0,1)]
            for t in range(10,513):
                pred.append(window_predict(m(x,o[t-9:t]))[:,-1].unsqueeze(0))
            p=torch.cat(pred).numpy()
            for t in (256,512):
                res.append(dict(a='window',split=split,s=s,style=style,t=t,mode='normal',**score(p[:t+1],g[:t+1].numpy(),o[:t].numpy())))
            print(s,split,style,flush=True)
            if split=='test' and s==7001:np.save('window_'+style+'.npy',p[:,0])
            Path('win.json').write_text(json.dumps(res))
