from pathlib import Path
import numpy as np,json,sys
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
data=json.load(open('data.json'))['test']
run=Path(sys.argv[1])/'artifacts'
out={f.stem:json.load(open(f)) for f in run.glob('*.json')}
assert len(out)==13 and all(len(v)==96 for v in out.values())
def dec(ids):return tok.decode(ids,skip_special_tokens=False).replace('\n','↵').replace('|','∣')
def arr(v,k='ids'):return np.array([r[k] for r in v])
def metrics(rows,native):
    ids=arr(rows);same=ids==arr(native)
    line=[same.sum(),same.all(1).sum(),round(same.cumprod(1).sum(1).mean(),2),
          round(arr(rows,'tf').mean(),4),np.isin(ids,[151643,151645]).any(1).sum()]
    if 'hit' in rows[0]:
        p=arr(rows,'ptr')
        line.extend([arr(rows,'hit')[:,0].sum(),arr(rows,'hit').sum(),(np.diff(np.sort(p,2),axis=2)>0).all(2).sum(),
                     round(arr(rows,'gate').mean(),3),round(arr(rows,'confidence').mean(),3)])
    return line
with open('RESULTS.md','w') as f:
    for title,sl in [('全部',slice(None)),('英文',slice(0,48)),('中文',slice(48,96))]:
        n=len(data[sl])
        print(f'\n## {title}，{n}题\n\n与原生逐位置比较。前缀为首次分叉前的平均相同长度。NLL 按参考续文逐词片给入。地址要求同时包含下一词片候选和两处原文词位，后续沿用初始目标。门值为网络输出，full 实际强制为 1。\n',file=f)
        print(f'组|相同位置/{8*n}|全段/{n}|前缀|参考 NLL|含结束符|首步地址/{n}|各步地址/{8*n}|各步三行不同/{8*n}|门值|平均最高概率',file=f)
        print('---|'*10+'---',file=f)
        for k,v in sorted(out.items()):print(k,*metrics(v[sl],out['native'][sl]),sep='|',file=f)
    print('\n## 条件正确性与退化对照\n',file=f)
    for s in ['8401','8402']:
        t=out['trained'+s];p=arr(t,'ptr')
        print('- 种子',s,'各行第1步选择下一词片的题数', (p[:,0]==0).sum(0).tolist(),'各行第1步选中两端之一的题数',[(np.array([r['gold'][1:] for r in data])==p[:,0,j,None]).any(1).sum().item() for j in range(3)],file=f)
        for k in ['soft','flat'+s,'swap'+s,'full'+s]:
            print('- 与',k,'自由输出不同的题数',(arr(t)!=arr(out[k])).any(1).sum(),file=f)
with open('EXAMPLES.md','w') as f:
    print('# 逐步转译\n\n固定 8401。每行列出 P 的最高候选和概率，下一词片候选记为「续」。它的内容为当前 Qwen 预测的软词向量，表内只显示其最高词片。其余候选为原文词。末列为三行门值，实际读回为软词向量加门控的语义差量。␠ 表示空格，↵ 表示换行，� 可能是字节片段。',file=f)
    for i in [0,48]+[i for i in range(96) if i not in [0,48]]:
        r=data[i];v=out['trained8401'][i]
        print('\n##',i,r['sid'],'\n\n输入',r['prefix'],'\n\n参考弧',r['rel'],*[r['words'][k-1] for k in r['gold'][1:]],file=f)
        for k in ['native','soft','trained8401','trained8402','full8401']:
            print('\n-',k,chr(96)+dec(out[k][i]['ids'])+chr(96),file=f)
        print('\n步|原生|连续输出|行1|行2|行3|门值\n---|---|---|---|---|---|---',file=f)
        for j in range(8):
            words=['续']+r['words']
            label=lambda k:dec([out[k][i]['ids'][j]]).replace(' ','␠')
            print(j+1,label('native'),label('trained8401'),*[f'{words[k]} {conf:.0%}' for k,conf in zip(v['ptr'][j],v['confidence'][j])],'/'.join(f'{g:.0%}' for g in v['gate'][j]),sep='|',file=f)
