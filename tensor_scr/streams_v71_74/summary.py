from pathlib import Path
import numpy as np,json
from collections import Counter
raw=json.loads(Path('scores.json').read_text())
if Path('win.json').is_file():raw+=json.loads(Path('win.json').read_text())
lines=[]
def emit(s=''):lines.append(s)
def row(cols):emit('|'+'|'.join(map(str,cols))+'|')
def title(s):emit();row(s.split());row(['---']*len(s.split()))
def get(a,style,t=512,split='test',mode='normal'):
    r=[q for q in raw if (q['a'],q['style'],q['split'],q['mode'],q['t'])==(a,style,split,mode,t)]
    if len(r)!=2:raise KeyError((a,style,split,mode,t))
    c=Counter()
    for q in r:c.update({k:v for k,v in q.items() if type(v)==int})
    return c
def pc(c,k,d='n'):
    b=c[d] if isinstance(d,str) else d
    return '—' if b==0 else f'{100*c[k]/b:.2f}'
arms=['v70','cont','idem','local','long','combo','joint','split','history','tokens']
if Path('win.json').is_file():arms.append('window')
emit('# v71–74 配对离线评估')
emit('每列为百分比，十项全对才判为完整。每格256条轨迹×两个训练种子，共512次，同一轨迹跨种子相关。全程包括初态。test 是熟悉编号新配对，novel 含新编号。每个运行计数及全部分母见 scores.json、win.json。')
for split in ['test','novel']:
    emit('\n## '+split)
    title('组别 重复256 重复512 重复全程512 变化256 变化512 变化全程512 行动512 初态')
    for a in arms:
        l=[get(a,k,t,split) for k in ('repeat','dense') for t in (256,512)]
        row([a,pc(l[0],'final'),pc(l[1],'final'),pc(l[1],'path'),pc(l[2],'final'),pc(l[3],'final'),pc(l[3],'path'),pc(l[3],'action'),pc(l[3],'start')])
    title('组别 真变化数 写对新值 另一箱正确 另一箱原对仍对 新旧值与身份优先均对 同值先对数 同值单次写坏率 重复末步虚构编号')
    for a in arms:
        d=get(a,'dense',512,split);r=get(a,'repeat',512,split)
        row([a,d['changed'],pc(d,'new','changed'),pc(d,'old','changed'),pc(d,'keep','keep_den'),pc(d,'joint','changed'),r['repeat_den'],pc(r,'bad','repeat_den'),pc(r,'invented')])
emit('\n## 固定权重干预，熟悉编号')
title('模型 操作 重复256 重复512 变化256 变化512 变化全程512')
for a,m in [('v70',m) for m in ['normal','C','R','P','RP','top']]+[('history','normal'),('history','nohist')]:
    row([a,m]+[pc(get(a,k,t,mode=m),'final') for k in ('repeat','dense') for t in (256,512)]+[pc(get(a,'dense',mode=m),'path')])
emit('C/R/P/RP 指逐步冻结相应通道。top 只允许门值更大的行写入，不改变其原门值。nohist 关闭历史残差。冻结 C 在静态流有效也无法证明会更新。')
emit('\n## 每128步交换一次传感器')
title('分层 模型 初态 首换 下一读数 256 512 全程512 P移植 P移植及读数均对')
for split in ['test','novel']:
    for a in ['joint','split']:
        r=get(a,'swap',512,split)
        row([split,a,pc(r,'start'),pc(r,'one'),pc(r,'two'),pc(get(a,'swap',256,split),'final')]+[pc(r,k) for k in ('final','path','edit','editboth')])
emit('\n## 临时别名上下文示范')
title('真实编号 别名 示范 映射正确 第一步 256 512 全程512 行动512')
for split in ['test','novel']:
    for ab in ['test','novel']:
        for m in ['zero','one','two','wrong']:
            r=get('demo','alias'+ab,512,split,m)
            row([split,ab,m,pc(r,'mapped','queries'),pc(r,'one'),pc(get('demo','alias'+ab,256,split,m),'final'),pc(r,'final'),pc(r,'path'),pc(r,'action')])
emit('\n## 种子敏感性')
title('模型 种子 重复512 变化512')
for a in arms:
    for seed in [7001,7002]:
        row([a,seed]+[pc(next(q for q in raw if (q['a'],q['split'],q['mode'],q['style'],q['s'],q['t'])==(a,'test','normal',k,seed,512)),'final') for k in ('repeat','dense')])
emit('\n## 末步差值，百分点')
emit('只对256条轨迹配对重采样，先在两个种子上求均值。区间不反映重新训练的种子不确定性，不做多重检验推断。')
title('实验 对照 流 差值 轨迹区间95%')
pairs=np.load('paired.npz')
idx=np.random.default_rng(744).integers(256,size=(4000,256))
for a,b in [('idem','cont'),('local','cont'),('long','cont'),('combo','long'),('history','long'),('history','nohist'),('split','joint')]:
    for k in (['repeat','dense'] if a!='split' else ['swap','repeat','dense']):
        def f(name):
            aa,m=('history','nohist') if name=='nohist' else (name,'normal')
            return np.mean([pairs[f'{aa}_{seed}_test_{k}_{m}_512'] for seed in [7001,7002]],0)
        d=(f(a)-f(b))*100
        row([a,b,k,round(d.mean(),2),str(np.round(np.quantile(d[idx].mean(1),[.025,.975]),2).tolist())])
Path('TABLES.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
