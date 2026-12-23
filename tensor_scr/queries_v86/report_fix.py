import json,numpy as np,sys
from pathlib import Path
from tokenizers import Tokenizer
root=Path(sys.argv[1])/'artifacts'
data=json.load(open('data.json'))['test']
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
def dec(v):
    return tok.decode(np.asarray(v).reshape(-1).tolist(),skip_special_tokens=False).replace(' ','␠').replace('\n','↵').replace('|','∣')
files={p.stem:dict(np.load(p)) for p in root.glob('*.npz')}
for n,d in files.items():
    assert all(np.isfinite(v).all() and len(v)==192 for v in d.values()),n
    if 'ref' in d:assert np.array_equal(d['ref'],files['query8601']['ref'])
def boot(x):
    b=np.random.default_rng(86000).integers(len(x),size=(5000,len(x)))
    return '%.3f [%.3f, %.3f]'%(x.mean(),*np.percentile(x[b].mean(1),[2.5,97.5]))
def fmt(x):return round(float(np.mean(x)),4)
def out(v):return ' / '.join('%.3f'%x for x in np.mean(v,0))
with open('RESULTS.md','w') as f:
    for title,sl in [('全体',slice(None)),('英文',slice(0,96)),('中文',slice(96,None))]:
        print('\n##',title,len(data[sl]),'题\n',file=f)
        print('正确内容读取 | KL ↓ | 下一词一致数 | 隐状态余弦\n---|---|---|---',file=f)
        for s in ['8601','8602']:
            for k,v in files['reader'+s].items():
                a,b,c=v[sl].T
                print(s+k,fmt(a),int(b.sum()),fmt(c),sep='|',file=f)
        print('\n组 | 首块两位全对 | 首块第二位 | 全程两位全对 | 全八位一致题数 | 逐位一致率 | 第2–8位一致率 | 逐位KL | 反馈行余弦 | 隐状态余弦 | 块内重复 | 真实第2位NLL\n'+'---|'*11+'---',file=f)
        for name,d in sorted(files.items()):
            if 'ids' not in d:continue
            y=d['ids'][sl];n=len(y)
            hit=y==d['ref'][sl].reshape(n,4,2)
            print(name,hit[:,0].all(1).sum(),hit[:,0,1].sum(),hit.all(2).sum(),hit.all((1,2)).sum(),fmt(hit),fmt(hit.reshape(n,8)[:,1:]),fmt(d['kl'][sl]),fmt(d['sim'][sl]),fmt(d['hidden'][sl]),fmt(y[:,:,0]==y[:,:,1]),fmt(d['nll'][sl,1]),sep='|',file=f)
        v=files['query8601']['ref'][sl].reshape(-1,4,2)
        print('\n原生块内重复',fmt(v[:,:,0]==v[:,:,1]),'，真实第2位条件 NLL',fmt(files['query8601']['native2'][sl]),file=f)
    print('\n## 逐步及题级区间\n',file=f)
    for s in ['8601','8602']:
        for tag in ['late','query','margin']:
            d=files[tag+s]
            y=d['ids'];ref=d['ref'].reshape(-1,4,2);hit=y==ref
            print('\n###',tag+s,'\n',file=f)
            for label,u in [('自由第一位',hit[:,:,0]),('自由第二位',hit[:,:,1]),('给真历史后第一位 CPU',np.load('corrected.npz')[tag+s][:,:,0]==ref[:,1:,0]),('两个位置平均 KL',d['kl'].mean(2)),('余弦',d['sim'])]:
                print('-',label,out(u),file=f)
            print('- 首个词片命中',hit[:,0,0].sum(),'。只对原生不同词的行余弦',fmt(d['sim'][ref[:,:,0]!=ref[:,:,1]]),file=f)
        for a,b in [('query'+s,'late'+s),('margin'+s,'query'+s),('query'+s+'D','query'+s),('query'+s+'E','query'+s)]:
            u=files[a];v=files[b]
            print('-',a,'减',b,'KL',boot((u['kl']-v['kl']).mean((1,2))),'余弦',boot((u['sim']-v['sim']).mean(1)),file=f)
        for k in ['D','E']:
            r=files['reader'+s]
            print('-',k,'减C 读取 KL',boot(r[k][:,0]-r['C'][:,0]),file=f)
with open('EXAMPLES.md','w') as f:
    print('# 实际八词片续写\n\n每个 Z 两行同时读出，P 是块内权重最大的一条边。␠ 为空格，↵ 为换行。单个词片可能是残缺字节，整段以合并文本为准。原生为教师贪心输出，不是事实真值。',file=f)
    for i in [0,96]+[j for j in range(len(data)) if j not in (0,96)]:
        row=data[i];ref=files['query8601']['ref'][i]
        print('\n##',i,row['sid'],'\n\n输入',row['prefix'],'\n\n原生',dec(ref),'\n\n原文',dec(row['suffix'][:8]),file=f)
        for s in ['8601','8602']:
            print('\n###',s,'\n',file=f)
            for k in ['late'+s,'query'+s,'margin'+s,'query'+s+'D','query'+s+'E']:
                v=files[k]
                print('\n',k,dec(v['ids'][i]),'\n\nZ | 原生同段 | 第一行 | 第二行 | 最强指向 | 读回向量余弦\n---|---|---|---|---|---',file=f)
                for j,(y,p,cs) in enumerate(zip(v['ids'][i],v['ptr'][i],v['sim'][i])):
                    links=' '.join(f'→{w.argmax()+1}({w.max():.0%})' for w in p)
                    print(j+1,dec(ref[2*j:2*j+2]),dec(y[0]),dec(y[1]),links,fmt(cs),sep='|',file=f)
