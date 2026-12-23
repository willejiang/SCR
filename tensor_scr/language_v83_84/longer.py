# Separate CPU float32, exploratory, never mixed with T4 statistics.
from net import *
from tokenizers import Tokenizer
import numpy as np
torch.set_num_threads(6)
q=Qwen('../reason_v5/qwen/model.safetensors','cpu')
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
rows=json.load(open('data.json'))['test']
rows=rows[:8]+rows[48:56]
@torch.no_grad()
def run(name):
    h,f,c=q.start(rows)
    model=None
    if name.isdigit():
        model=Adapter()
        model.load_state_dict(torch.load('scr8401/artifacts/s'+name+'.pt',map_location='cpu',weights_only=True)['model'])
    seq=[];trace=[]
    for j in range(32):
        logits=q.logits(h);ids=logits.argmax(1);seq.append(ids)
        if name=='native':z=q.e[ids][:,None]
        elif name=='soft':z=q.soft(logits)[:,None].expand(-1,3,-1)
        else:
            r,p,g=model(h,f);base=q.soft(logits)
            z=build(base,f,p,g,'trained')
            cos=F.cosine_similarity(z,base[:,None],dim=-1)
            trace.append(dict(p=p.argmax(2).tolist(),cos=cos.tolist(),g=g[:,:,0].tolist()))
        h,c=q.step(z,c)
    ids=torch.stack(seq,1)
    return dict(ids=ids.tolist(),text=[tok.decode(row,skip_special_tokens=False) for row in ids.tolist()],trace=trace)
d={}
for k in ['native','soft','8401','8402']:
    d[k]=run(k)
    hit=np.array(d[k]['ids'])==np.array(d['native']['ids'])
    print(k,hit.reshape(16,4,8).sum((0,2)),hit.all(1).sum(),flush=True)
json.dump(d,open('longer.json','w'),ensure_ascii=False)
with open('LONGER.md','w') as f:
    print('# CPU 32 步补充样例\n\n固定前八例每语言。FP32 与 T4 结果分列，遇结束符展示截断，统计固定 32 步。相似度指三行回灌向量各自与软词嵌入的余弦。',file=f)
    for i,row in enumerate(rows):
        print('\n##',row['sid'],'\n\n',row['prefix'],file=f)
        for k in d:print('\n-',k,d[k]['text'][i].split('<|im_end|>')[0].split('<|endoftext|>')[0],file=f)
        print('\n步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦\n---|---|---|---|---|---',file=f)
        for j,t in enumerate(d['8401']['trace']):
            token=d['8401']['ids'][i][j]
            print(j+1,tok.decode([token],skip_special_tokens=False).replace('\n','↵').replace(' ','␠'),*[(['续']+row['words'])[k] for k in t['p'][i]],'/'.join('%.3f'%v for v in t['cos'][i]),sep='|',file=f)
            if token in [151643,151645]:break
