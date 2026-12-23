import json,collections
load=lambda p:json.load(open(p,encoding='utf-8-sig'))
key=load('key.json')
t=collections.defaultdict(list)
errors=[]
for j in range(4):
    scores=load(f'judge{j}.txt')
    for row in load(f'blind{j}.json'):
        k=str(row['id'])
        seen={}
        for label,answer in row['answers'].items():
            score=scores[k][label]
            assert score in (0,1,2)
            if answer in seen and seen[answer]!=score:errors.append((k,label))
            seen[answer]=score
            t[key[k][label]].append(score)
print("inconsistent",errors)
for k,v in t.items():
    assert len(v)==16
    print(k,[v.count(s) for s in range(3)],sum(v)/16)
