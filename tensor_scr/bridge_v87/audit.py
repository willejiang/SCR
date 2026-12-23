from pathlib import Path
import numpy as np,sys
for f in sorted((Path(sys.argv[1])/'artifacts').glob('*.npz')):
    a=np.load(f)
    p=a['ptr']
    same=(p.argmax(-1)==p.argmax(-1)[:,:,:1]).all(-1)
    y=a['ref'].reshape(192,3,4)
    n=a['ids']
    good=(n==y)
    print(f.stem,'same P',round(same.mean(),3),'avg max',round(p.max(-1).mean(),3),'first prefix 1/2/3/4',(good[:,0].cumprod(1)).sum(0),'matched count per first block',np.bincount(good[:,0].sum(1),minlength=5))
    for key in ('shuffle','zero12','meanonly','noS'):
        if key in a:
            u=a[key]
            print(key,'row2 hits',int((u[:,0,1]==y[:,0,1]).sum()),'5-12',round((u[:,1:]==y[:,1:]).mean(),4),'all same',round((u==u[:,:,:1]).all(2).mean(),4))
