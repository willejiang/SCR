from pathlib import Path
import torch,sys,re
base=Path(sys.argv[1])
def model(f):return torch.load(f,map_location='cpu',weights_only=True)['model']
a=model(base/'artifacts/D9101.pt');b=model(Path('../locate_v95/scr9501/artifacts/C.pt'))
assert a.keys()==b.keys()
print('exact parameter tensors',sum(torch.equal(a[k],b[k]) for k in a),len(a),'max diff',max(float((a[k]-b[k]).abs().max()) for k in a))
print('nominal params',sum(x.numel() for x in a.values()))
text=(base/'run.txt').read_text()
times=re.findall(r'fit (\w+) 1200 [\d.]+ ([\d.]+)',text)
assert len(times)==12
for k in 'ABCDES':print(k,sum(float(t) for n,t in times if n.startswith(k))/2)
print('total seconds',sum(float(t) for n,t in times))
