from collections import Counter
import json
rows=[json.loads(s) for s in open('rows.jsonl')]
print('''# 每个种子的独立结果

每个格子给正确次数。分模式各 32 题，其余各 96 题。地址取平均读权重最高的实体行，联合要求地址、运动、终点全部正确。仅换签联合要求换签后地址及终点正确，分母是指定记录的 32 题。正确强读只改最终 Attention 分布。

组|种子|记录数|指定|最早|最新|地址|运动|终点|联合|实体|正确强读终点|仅换签联合
---|---|---|---|---|---|---|---|---|---|---|---|---''')
for a in 'ABCD':
    for s in (8101,8102):
        for l in (8,32,128,256,512):
            b=[r for r in rows if (r['arm'],r['s'],r['l'])==(a,s,l)]
            assert len(b)==96
            print(a,s,l,*[sum(r['addr'] for r in b[j::3]) for j in range(3)],*[sum(r[k] for r in b) for k in ('addr','motion','end')],sum(r['motion'] and r['addr'] and r['end'] for r in b),sum(r['entity'] for r in b),sum(r['oracle'] for r in b),sum(r['swapJoint'] for r in b[::3]),sep='|')
print('\n## 512 条时询问最新记录，排在首位的记录号及次数（前五项）\n')
for a in 'ABCD':
    for s in (8101,8102):
        print('-',a,s,Counter(r['top']//4+1 for r in rows if (r['arm'],r['s'],r['l'],r['j']%3)==(a,s,512,2)).most_common(5))
