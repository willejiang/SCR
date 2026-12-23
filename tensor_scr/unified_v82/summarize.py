import json
from collections import Counter
rows=[json.loads(s) for s in open('rows.jsonl')]
assert len(rows)==3840
print('## 同一批新题上的比较')
print('每档 96 题，每种模式 32 题。两种子各计一次。精确地址按末端读权重最大的物理行。终点为第二块全字段正确，含提前停后强制检查的第二步。联合要求地址和两块都正确，v82 还要求停止时机正确。')
print()
print('版本|组|长度|按签名 /64|最早 /64|最新 /64|精确行 /192|运动 /192|终点 /192|联合 /192')
print('---|'*9+'---')
for v in (81,82):
    for arm in 'BC':
        for length in (8,32,128,256,512):
            p=[r for r in rows if (r['version'],r['arm'],r['length'])==(v,arm,length)]
            assert len(p)==192
            print(v,arm+'+' if arm=='B' else arm,length,*[sum(r['addr'] for r in p[j::3]) for j in range(3)],*[sum(r[k] for r in p) for k in ['addr','motion','end','joint']],sep='|')
print()
print('## v82 分种子诊断')
print('每行分母 96。严格生成要求两块和停机全对。教师、强读、清零只统计终点，位置偏移只看地址。误查动作统计首选落在动作块的次数。')
print()
print('组|种子|长度|地址|运动|终点|停止时机|提前停|严格生成|联合|教师|强读|清零|查询位置+1|误查动作')
print('---|'*14+'---')
for arm in 'BC':
    for s in (8201,8202):
        for l in (8,32,128,256,512):
            p=[r for r in rows if (r['arm'],r['seed'],r['length'])==(arm,s,l)]
            print(arm,s,l,*[sum(r[k] for r in p) for k in ['addr','motion','end','stop','early','strict','joint','teacher','oracle','zero','shiftAddr','action']],sep='|')
print()
print('## 512 条，查询最新时，模型首选的历史序号（出现次数前五），513 为动作块')
print()
for arm in 'BC':
    for s in (8201,8202):
        p=[r for r in rows if (r['arm'],r['seed'],r['length'],r['j']%3)==(arm,s,512,2)]
        print('-',arm,s,Counter(1+r['top']//4 for r in p).most_common(5))
