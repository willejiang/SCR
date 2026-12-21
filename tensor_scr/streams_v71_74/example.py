import json,numpy as np
from pathlib import Path
tr=json.loads(Path('traces.json').read_text())
def show(q):
    a,b,c,d,w,v,i,j,p,k=q
    return f'红{a}{b}号{w+1}kg{"轻" if i else "重"}，蓝{c}{d}号{v+1}kg{"轻" if j else "重"}，{"红蓝"[p]}优先，'+['红轻运','红重运','蓝轻运','蓝重运','合运'][k]
def msg(o):
    k,t,w=o
    return '交换传感器' if k==3 else f'{t//5}{t%5}号报告{w+1}kg'
lines=['# 固定轨迹的 Decoder 实际转译','熟悉编号留出，生成种子741031，第0条，模型种子7001。三种流有相同初始事实，分别运行。轻重和行动均来自分类头。']
for style in ['repeat','dense','swap']:
    methods=['v70','cont','idem','local','long','combo','joint','split','history','tokens'] if style!='swap' else ['joint','split']
    traces={a:tr[a+'_'+style+'_normal'] for a in methods}
    ref=traces[methods[0]]
    if style!='swap' and Path('window_'+style+'.npy').is_file():
        traces['window']={'p':np.load('window_'+style+'.npy').tolist()}
    assert all(t.get('g',ref['g'])==ref['g'] and t.get('obs',ref['obs'])==ref['obs'] for t in traces.values())
    lines+=['','## '+style,'','|组|首错步|首错时应有|首错时读出|第512步读出|','|---|---|---|---|---|']
    ts={0,1,2,256,512}
    for a,t in traces.items():
        f=next((i for i,(p,g) in enumerate(zip(t['p'],ref['g'])) if p!=g),None)
        if f is not None and a in ('v70','split','joint','history','combo'):ts.update([max(f-1,0),f,min(512,f+1)])
        err='无|—|—' if f is None else f"{f}|{show(ref['g'][f])}|{show(t['p'][f])}"
        lines.append(f"|{a}|{err}|{show(t['p'][-1])}|")
    if style=='swap':ts.update([128,129,130,257,258,385,386])
    for i in sorted(ts):
        lines+=['',f"### 第{i}步 "+(msg(ref['obs'][i-1]) if i else '初态'),'',f"- 参考　{show(ref['g'][i])}"]
        for a,t in traces.items():
            lines.append(f"- {a}　{show(t['p'][i])}")
    with open(style+'.tsv','w',encoding='utf-8-sig') as f:
        print('时刻','输入','应有',*traces,sep='\t',file=f)
        for i in range(513):
            print(i,msg(ref['obs'][i-1]) if i else '初态',show(ref['g'][i]),*[show(t['p'][i]) for t in traces.values()],sep='\t',file=f)
Path('EXAMPLES.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
