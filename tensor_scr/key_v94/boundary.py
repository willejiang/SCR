# Additional diagnostic, same two seeds. Intervals describe test text sampling only.
import numpy as np,json,sys
from pathlib import Path
te=json.load(open('data.json'))['test'];base=Path(sys.argv[1])/'artifacts'
rng=np.random.default_rng(9433)
for lang in ('all','en','zh'):
    inds=[i for i,a in enumerate(te) if a['complex'] and (lang=='all' or a['lang']==lang)]
    keys=[te[i]['sid'].rsplit('-',1)[0] if te[i]['lang']=='en' else 'zh'+str(int(te[i]['sid'].split('-s')[-1])//40) for i in inds]
    _,cl=np.unique(keys,return_inverse=True)
    n=cl.max()+1
    weights=rng.multinomial(n,np.ones(n)/n,2000)
    def jac(group):
        x,y=[np.load(base/f'{group}{seed}.npz')['merge'][inds].astype(bool) for seed in (9101,9102)]
        a,b=[np.bincount(cl,weights=z.sum(1),minlength=n) for z in [x&y,x|y]]
        return 100*a.sum()/b.sum(),100*(weights@a)/(weights@b)
    for k in 'ABCD':
        x,u=jac(k+'0');y,v=jac(k+'1')
        print(lang,k,round(x,2),round(y,2),round(y-x,2),np.quantile(v-u,[.025,.975]).round(2))
