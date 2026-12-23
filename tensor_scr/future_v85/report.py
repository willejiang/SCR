from pathlib import Path
import numpy as np,json,sys
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
rows=json.load(open('data.json'))['test']
root=Path(sys.argv[1])/'artifacts'
D={}
for path in sorted(root.glob('*.npz')):
    d=dict(np.load(path))
    assert d['ref'].shape[0]==256 and all(np.isfinite(x).all() for x in d.values())
    D[path.stem]=d
assert len(D)==20
ref=D['normal8501k4']['ref'].reshape(256,12)
assert all(np.array_equal(d['ref'].reshape(256,12),ref) for d in D.values())
def paired_boot(x,y,seed=85003):
    d=np.asarray(x,float)-np.asarray(y,float)
    ix=np.random.default_rng(seed).integers(0,len(d),(10000,len(d)))
    return '%.3f [%.3f, %.3f]'%(d.mean(),*np.percentile(d[ix].mean(1),[2.5,97.5]))
def pct(x):return '%.1f'%(100*np.mean(x))
def dec(v):return tok.decode(np.asarray(v).reshape(-1).tolist(),skip_special_tokens=False).replace('\n','↵').replace('|','∣').replace(' ','␠')
with open('RESULTS.md','w') as f:
    for title,sl in [('全体',slice(None)),('英文',slice(0,128)),('中文',slice(128,256))]:
        print('\n##',title,'\n',file=f)
        print('组别|边界 KL ↓|边界下一词一致 %|边界余弦|块内 KL ↓|首位 %|其余 %|整块 %|首块全对 %|全12位一致题数|原生 NLL|按块 NLL',file=f)
        print('---|'*11+'---',file=f)
        for name,v in D.items():
            a=v['ids'][sl]==v['ref'][sl]
            avg=lambda k:round(float(v[k][sl].mean()),4)
            print(name,avg('nextKL'),pct(v['next'][sl]),avg('cos'),avg('obsKL'),pct(a[:,:,0]),pct(a[:,:,1:]),pct(a.all(2)),pct(a[:,0].all(1)),a.all((1,2)).sum(),avg('nativeNLL'),avg('realNLL'),sep='|',file=f)
    print('\n## 分步与配对\n\n块内翻译与教师各偏移一致率，边界后 KL 和下一词一致率随步数变化。差值为正常减去重复第一行，负 KL 差有利。',file=f)
    for k in (2,4):
        for s in ('8501','8502'):
            v=D['normal'+s+'k'+str(k)];base=D['first'+s+'k'+str(k)]
            a=v['ids']==v['ref']
            print('\n###',s,'跨度',k,'\n',file=f)
            for label,x in [('首块各位置',a[:,0]),('全程各位置',a.mean(1)),('边界 KL',v['nextKL']),('边界下一词',v['next']),('第一行重复的边界 KL',base['nextKL'])]:
                print('-',label,np.round(x.mean(0),4).tolist(),file=f)
            print('- 首块超过一位正确',int((a[:,0].sum(1)>=2).sum()),'全程超过一位正确',int((a.sum(2)>=2).sum()),'总块数',a.shape[0]*a.shape[1],file=f)
            for mode in ('first','warm','noP','flat'):
                z=D[mode+s+'k'+str(k)]
                print('- 相对',mode,'每题边界 KL 差',paired_boot(v['nextKL'].mean(1),z['nextKL'].mean(1)),file=f)
            p=v['pairs']
            print('- 同首词测试',len(p)//2,'对，分别按原样、换后两行、重复第一行统计。负对数损失越低越好。',file=f)
            for j,n in [(1,'正常'),(4,'交换'),(7,'重复')]:
                own,other,kl=p[:,j:j+3].T
                print('-',n,'自身后文 NLL',round(own.mean(),3),'另一后文 NLL',round(other.mean(),3),'自身胜率',pct(own<other),'边界 KL',round(kl.mean(),3),file=f)
            for field,j in [('后文 NLL',1),('边界 KL',3)]:
                mean=lambda x:x.reshape(-1,2).mean(1)
                print('- 同首词配对',field,'原样减交换',paired_boot(mean(p[:,j]),mean(p[:,j+3])),'原样减重复',paired_boot(mean(p[:,j]),mean(p[:,j+6])),file=f)
with open('EXAMPLES.md','w') as f:
    print('# 256 题的实际转译\n\n␠ 表示空格，↵ 表示换行。单个词片可能出现残缺字节 �。首行先显示合并后的文本。同行各列同时产生。三行取各自读回前的词表最高分候选，箭头列为块内最强连边，非原文地址。最后一列为独立并行转译，未反馈。',file=f)
    for i in [0,128]+[i for i in range(256) if i not in [0,128]]:
        r=rows[i]
        print('\n##',i,r['sid'],'\n\n输入',r['prefix'],'\n\n原生',dec(ref[i]),'\n\n语料原文',dec(r['suffix']),file=f)
        for k in [2,4]:
            for s in ['8501','8502']:
                a=D['normal'+s+'k'+str(k)]
                print('\n###',s,'跨度',k,'\n\n合并',dec(a['ids'][i]),'\n\nZ|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译\n---|---|---|---|---|---|---',file=f)
                for j,ids in enumerate(a['ids'][i]):
                    links=' '.join(f'→{v+1}({w:.0%})' for v,w in zip(a['top'][i,j],a['mass'][i,j]))
                    print(j+1,dec(a['ref'][i,j]),*[dec(x) for x in a['rows'][i,j]],links,dec(ids),sep='|',file=f)
