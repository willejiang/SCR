import collections,json
load=lambda f:json.load(open(f,encoding='utf-8-sig'))
key=load('key.json')
scores=collections.defaultdict(list)
for i in range(4):
    grades=load(f'judge{i}.txt')
    for row in load(f'blind{i}.json'):
        k=str(row['id'])
        seen={}
        for lab,text in row['answers'].items():
            assert len(grades[k])==5
            s=grades[k]['abcde'.index(lab)]
            assert len(s)==2 and all(t in (0,1,2) for t in s)
            if text in seen and seen[text]!=s:print('inconsistent',k,lab)
            seen[text]=s
            scores[key[k][lab]].append(s)
for n in sorted(scores):
    assert len(scores[n])==16
    print(n,[(sum(x)/16,[x.count(a) for a in range(3)]) for x in zip(*scores[n])])
