from collections import Counter
from tokenizers import Tokenizer
import json,numpy as np
from pathlib import Path
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
data=json.load(open('data.json'))
for seed in (9101,9102):
    for k in 'BCE':
        path=Path('repair/scr9202/artifacts')/f'{k}{seed}.npz'
        pred=np.load(path)['pred']
        off=len(data['test'])
        norm=Counter()
        err={a:Counter() for a in ['voice','coord','attr']}
        graph=np.load(path.with_name(f'graph{seed}.npz'))
        for ix,a in enumerate(data['graph']):
            passrow=[]
            for w,sp in zip(a['w'],a['spans']):
                y=pred[off];off+=1
                got=y[y>=0].tolist()
                passrow.append(tok.decode(got,skip_special_tokens=False).strip()==w)
                if got!=[a['ids'][i] for i in sp]:
                    err[a['tag']][(w,tok.decode(got,skip_special_tokens=False))]+=1
            p=a['focus'][1:3] if a['tag']=='coord' else a['focus'][:2]
            eligible=all(list(graph['out'][ix,j])==[a['r'][j],a['h'][j]] for j in p)
            norm[a['tag']]+=int(eligible and all(passrow[j] for j in a['focus']))
        print('TRIM eligible+focus text',k,seed,norm)
        assert off==len(pred)
        for tag,c in err.items():print(k,seed,tag,c.most_common(5))


