from pathlib import Path
def old(n):return Path('../roles_v90/'+n).read_text()
def save(n,s):Path(n).write_text(s)
s=old('data.py').split('for k in [\'voice\',\'attr\',\'coord\',\'nest\']:')[0]
s=s.replace('if a and len','if a and max(map(len,a["spans"]))<=12 and len').replace("'compare_v89'","'compare_v89','roles_v90'").replace('9020','9120')
s=s.replace('901000','911000').replace('for a in v)','for a in v if isinstance(a,dict))')
save('data.py',s+'''
prior=json.load(open('../roles_v90/data.json'))
used={tuple(a['w']) for split in prior.values() if isinstance(split[0],dict) for a in split}
for k in ['voice','attr','coord','nest']:
    for i in range(320):train.extend(gen('train',k,i))
    used.update(tuple(a['w']) for a in train)
    n=0
    for i in range(2000):
        vals=gen('test',k,i)
        if any(tuple(a['w']) in used for a in vals):continue
        test.extend(vals);n+=1;used.update(tuple(a['w']) for a in vals)
        if n==96:break
    assert n==96
def phrase(t,tag,i):
    return row(tag,tag+str(i),['They','recorded',t,'.'],[2,1,3,0],[1,1,1,3],[2,1,3,0],focus=[2])
def pack(t):return tok.encode(' '+t).ids
rng=random.Random(917)
pairs=[('15','51'),('41','14'),('4 kg','40 kg'),('(12,34)','(34,12)'),('New York','York New'),('red box','blue box')]
for line in open('flash_pairs.txt',encoding='utf-8-sig'):
    a,b=json.loads(line)
    if sorted(pack(a))==sorted(pack(b)):pairs.append((a,b))
for i,(a,b) in enumerate(pairs):
    for j,t in enumerate((a,b)):test.append(phrase(t,'probe',i*2+j))
for i in range(48):
    u,v=rng.sample(range(10,90),2)
    while (u+v)%4!=0 or {u,v}=={12,34}:u,v=rng.sample(range(10,90),2)
    for j,t in enumerate((f'({u},{v})',f'({v},{u})')):test.append(phrase(t,'pair',2*i+j))
for i in range(400):
    u,v=rng.sample(range(10,90),2)
    while (u+v)%4==0 or {u,v}=={12,34}:u,v=rng.sample(range(10,90),2)
    t=[f'({u},{v})',str(rng.choice([n for n in range(1,90) if n not in [4,40]]))+' kg',rng.choice(adj)+' '+rng.choice(obj),rng.choice(names)+' '+rng.choice(verbs)+' '+rng.choice(names)][i%4]
    if t in ['red box','blue box']:t='orange bowl'
    train.append(phrase(t,'pack',i))
random.Random(9111).shuffle(train)
assert not {tuple(a['w']) for a in train}&{tuple(a['w']) for a in test}
assert all(tuple(a['w']) not in used or a['tag'] in ['voice','attr','nest','coord'] for a in test)
assert max(len(p) for a in train+test for p in a['spans'])<=12
print(len(train),len(test),collections.Counter(a['tag'] for a in test))
json.dump(dict(train=train,test=test,roles=roles,syn=syn),open('data.json','w'),ensure_ascii=False)
''')
for n in ['remote.sh','launch.sh']:save(n,old(n).replace('v90','v91').replace('test.py data.json','test.py flash_pairs.txt data.json'))

