from pathlib import Path
import numpy as np
t=Path('RESULTS.md').read_text().splitlines()
def values(prefix):
    line=next(x for x in t if x.startswith('|'+prefix+'|'))
    return line.split('|')[1:-1]
def f(t):return int(t.split('/')[0])
def frac(t):
    a,b=t.split('/');return int(a)/int(b)
print('# v94 两次测量汇总\n\n相同题目跨种子重复测量，分母并非独立新增样本。0 只重构，1 加编辑目标。')
print('\n|组|关系召回 %|联合召回 %|词汇 %|合并率 %|边界交并 %|R 原对/干净/联合|P 原对/干净/联合|R 公共子集|P 公共子集|')
print('|'+'---|'*10)
for name in ['A0','A1','B0','B1','C0','C1','D0','D1']:
    names=[name+seed for seed in ['9101','9102']]
    q=[values(k+'|all') for k in names]
    cells=[name]+[f'{np.mean([frac(row[j])*100 for row in q]):.2f}' for j in [4,7,3,2]]+[values(name+'|all')[7]]
    for op in 'RP':
        a=[values(k+'|all|'+op) for k in names]
        cells+=['、'.join(str(sum(int(b[j]) for b in a)) for j in [4,7,9])+' / '+str(sum(int(b[3]) for b in a))]
    for op in 'RP':
        a=[values('both|'+k+'|'+op) for k in names]
        cells+=[str(sum(int(b[4]) for b in a))+'/'+str(sum(int(b[3]) for b in a))]
    print('|'+'|'.join(cells)+'|')
print('\n原对为初始两条参考边都正确，干净还要编辑命中且其他关系不变，联合进一步要求两端词正确。公共子集要求同种子全部八个配置均已读对，只计干净成功。')
print('\n|组|语言|词汇 %|关系 %|联合 %|完整图正确数|')
print('|'+'---|'*6)
for arm in 'ABCD':
    for loss in '01':
        for lang in ['en','zh']:
            q=[values(arm+loss+seed+'|'+lang) for seed in ['9101','9102']]
            print('|'+'|'.join([arm+loss,lang]+[f'{np.mean([frac(row[j])*100 for row in q]):.2f}' for j in [3,4,7]]+['、'.join(row[9] for row in q)])+'|')

