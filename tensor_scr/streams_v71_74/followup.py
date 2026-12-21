"""Post hoc two-call stability diagnostic. Same inputs as locked scores."""
from evaluate import *
summary={}
for a in ['v70','cont','idem','local','long','combo','joint','split','history']:
    for s in seeds:
        m=load(a,s)
        x,o,g=pack(make('test',256,2,741031,'repeat'),'cpu')
        z=m.start(x)[0]
        z1,w=m.step(z,o[0],[])
        z2,_=m.step(z1,o[0],[z])
        summary[a+str(s)]={'mse':float((z1-z2).square().mean()),'correct':int((predict(m.readout(z2))==g[0]).all(1).sum())}
Path('followup.json').write_text(json.dumps(summary,indent=1))
